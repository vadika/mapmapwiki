# Project Summary: Wikimapia Proxy for Leaflet

This project provides a Python-based proxy server that allows using Wikimapia as a transparent layer in Leaflet maps.

## Features Implemented

1. **Tile Proxy**:
   - Transparent proxy for Wikimapia tiles
   - Handles coordinate system conversion (XYZ to TMS)
   - Returns PNG images directly from Wikimapia

2. **API Endpoints**:
   - Place details endpoint (`/api/place/{id}`)
   - Search places endpoint (`/api/search`)
   - Health check endpoint (`/health`)

3. **Caching**:
   - In-memory caching for API responses
   - Configurable cache TTL via environment variables

4. **Security & Compatibility**:
   - CORS support for web applications
   - Environment-based configuration
   - Docker support for easy deployment

5. **Documentation & Testing**:
   - Comprehensive README with setup instructions
   - Test script for verifying functionality
   - Demo HTML file showing integration with Leaflet

## File Structure

```
wikimapia-proxy/
├── .env                  # Environment variables (API key, cache settings)
├── .env.example          # Example environment variables file
├── .gitignore            # Git ignore file
├── Dockerfile            # Docker configuration
├── Makefile              # Common tasks automation
├── README.md             # Project documentation
├── demo.html             # Leaflet integration demo
├── docker-compose.yml    # Docker Compose configuration
├── main.py               # Main application code
├── requirements.txt      # Python dependencies
├── start.sh              # Startup script
└── test_proxy.py         # Test script
```

## Usage with Leaflet

The proxy can be used as a transparent layer in Leaflet:

```javascript
// Add Wikimapia layer using our proxy
var wikimapiaLayer = L.tileLayer('http://localhost:8000/tiles/{z}/{x}/{y}.png', {
    attribution: 'Wikimapia',
    maxZoom: 18
}).addTo(map);
```

## Deployment

1. Clone the repository
2. Update the `.env` file with your Wikimapia API key
3. Run with Docker Compose:
   ```bash
   docker-compose up --build
   ```
4. Access the proxy at `http://localhost:8000`

## API Endpoints

- `GET /` - Root endpoint with service information
- `GET /health` - Health check endpoint
- `GET /tiles/{z}/{x}/{y}.png` - Wikimapia tiles
- `GET /api/place/{id}` - Place details
- `GET /api/search` - Search places

## Configuration

Environment variables:
- `WIKIMAPIA_API_KEY` - Your Wikimapia API key
- `CACHE_TTL` - Cache time-to-live in seconds (default: 3600)
- `CACHE_DIR` - Cache directory path (default: ./cache)