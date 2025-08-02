from fastapi import FastAPI, HTTPException, Response
from fastapi.middleware.cors import CORSMiddleware
import requests
import os
from PIL import Image
import io
import hashlib
import json
import time
from typing import Optional
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

app = FastAPI(title="Wikimapia Proxy")

# Add CORS middleware to allow requests from any origin
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Get Wikimapia API key from environment variable
WIKIMAPIA_API_KEY = os.environ.get("WIKIMAPIA_API_KEY")
if not WIKIMAPIA_API_KEY:
    print("Warning: WIKIMAPIA_API_KEY environment variable not set")

# Wikimapia API base URL
WIKIMAPIA_API_URL = "http://api.wikimapia.org"

# Cache settings
CACHE_TTL = int(os.environ.get("CACHE_TTL", 3600))  # 1 hour default
CACHE_DIR = os.environ.get("CACHE_DIR", "./cache")

# Simple in-memory cache
cache = {}

def get_cache_key(url: str, params: dict) -> str:
    """Generate a cache key based on URL and parameters"""
    key_str = url + json.dumps(params, sort_keys=True)
    return hashlib.md5(key_str.encode()).hexdigest()

def get_from_cache(key: str) -> Optional[dict]:
    """Retrieve item from cache if it exists and is not expired"""
    if key in cache:
        item = cache[key]
        if time.time() - item['timestamp'] < CACHE_TTL:
            return item['data']
        else:
            # Remove expired item
            del cache[key]
    return None

def save_to_cache(key: str, data: dict):
    """Save item to cache with timestamp"""
    cache[key] = {
        'data': data,
        'timestamp': time.time()
    }

@app.get("/")
async def root():
    return {"message": "Wikimapia Proxy for Leaflet", "docs": "/docs"}

@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {"status": "healthy", "timestamp": time.time()}

@app.get("/tiles/{z}/{x}/{y}.png")
async def get_tile(z: int, x: int, y: int):
    """Get a Wikimapia tile as PNG image"""
    # Wikimapia uses TMS coordinate system, which is different from XYZ
    # We need to convert Y coordinate: TMS Y = (2^z - 1) - XYZ Y
    tms_y = (2**z - 1) - y
    
    # Build the tile URL
    tile_url = f"http://i1.wikimapia.org/?x={x}&y={tms_y}&zoom={z}"
    
    try:
        # Fetch the tile from Wikimapia
        response = requests.get(tile_url)
        response.raise_for_status()
        
        # Return the image with proper content type
        return Response(content=response.content, media_type="image/png")
    except requests.RequestException as e:
        raise HTTPException(status_code=500, detail=f"Error fetching tile: {str(e)}")

@app.get("/api/place/{place_id}")
async def get_place(place_id: int):
    """Get details of a specific place by ID"""
    if not WIKIMAPIA_API_KEY:
        raise HTTPException(status_code=500, detail="WIKIMAPIA_API_KEY not set")
    
    params = {
        "function": "place.getbyid",
        "id": place_id,
        "key": WIKIMAPIA_API_KEY,
        "format": "json"
    }
    
    # Check cache first
    cache_key = get_cache_key(WIKIMAPIA_API_URL, params)
    cached_data = get_from_cache(cache_key)
    if cached_data:
        return cached_data
    
    try:
        response = requests.get(WIKIMAPIA_API_URL, params=params)
        response.raise_for_status()
        data = response.json()
        
        # Save to cache
        save_to_cache(cache_key, data)
        
        return data
    except requests.RequestException as e:
        raise HTTPException(status_code=500, detail=f"Error fetching place: {str(e)}")

@app.get("/api/search")
async def search_places(query: str, x: float = 0, y: float = 0, z: int = 10):
    """Search for places"""
    if not WIKIMAPIA_API_KEY:
        raise HTTPException(status_code=500, detail="WIKIMAPIA_API_KEY not set")
    
    params = {
        "function": "place.search",
        "key": WIKIMAPIA_API_KEY,
        "format": "json",
        "q": query,
        "x": x,
        "y": y,
        "z": z
    }
    
    # Check cache first
    cache_key = get_cache_key(WIKIMAPIA_API_URL, params)
    cached_data = get_from_cache(cache_key)
    if cached_data:
        return cached_data
    
    try:
        response = requests.get(WIKIMAPIA_API_URL, params=params)
        response.raise_for_status()
        data = response.json()
        
        # Save to cache
        save_to_cache(cache_key, data)
        
        return data
    except requests.RequestException as e:
        raise HTTPException(status_code=500, detail=f"Error searching places: {str(e)}")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)