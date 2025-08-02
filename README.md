# Wikimapia Proxy for Leaflet

This project provides a Python-based proxy server that allows using Wikimapia as a transparent layer in Leaflet maps.

## Features
- Transparent proxy for Wikimapia API
- CORS support for web applications
- Docker support for easy deployment
- Caching for improved performance

## Prerequisites
- Docker and Docker Compose
- Wikimapia API key (get one from https://wikimapia.org/api/)

## Setup
1. Clone the repository
2. Copy `.env.example` to `.env` and update with your Wikimapia API key:
   ```bash
   cp .env.example .env
   # Edit .env with your actual API key
   ```
   The API key has already been set in the .env file.
3. Run the startup script:
   ```bash
   ./start.sh
   ```
   Or manually build and run with Docker Compose:
   ```bash
   docker-compose up --build
   ```
4. Access the proxy at `http://localhost:8115`

## Usage
The proxy exposes the following endpoints:
- `/tiles/{z}/{x}/{y}.png` - Wikimapia tiles
- `/api/place/{id}` - Place details
- `/api/search` - Search places

## Using with Leaflet
The proxy can be used as a transparent layer in Leaflet:

```javascript
// Add Wikimapia layer using our proxy
var wikimapiaLayer = L.tileLayer('http://localhost:8000/tiles/{z}/{x}/{y}.png', {
    attribution: 'Wikimapia',
    maxZoom: 18
}).addTo(map);
```

See `demo.html` for a complete example.

## API Endpoints

### GET /tiles/{z}/{x}/{y}.png
Returns a Wikimapia tile as a PNG image.

### GET /health
Health check endpoint that returns the status of the service.

### GET /api/place/{id}
Returns details of a specific place by ID.

Parameters:
- `id` (integer): The Wikimapia place ID

### GET /api/search
Search for places.

Parameters:
- `query` (string): Search query
- `x` (float, optional): Longitude for location-based search
- `y` (float, optional): Latitude for location-based search
- `z` (integer, optional): Zoom level for location-based search

## Configuration
Set the `WIKIMAPIA_API_KEY` environment variable with your Wikimapia API key.