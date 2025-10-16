# Prettymaps Backend API

FastAPI backend for generating beautiful map visualizations.

## API Endpoints

### GET /
Welcome message and API information

### GET /health
Health check endpoint

### GET /presets
Returns available map style presets

**Response:**
```json
[
  {
    "name": "default",
    "description": "Classic colorful style",
    "settings": {...}
  }
]
```

### POST /generate
Generate a map based on parameters

**Request Body:**
```json
{
  "location": "Times Square, New York",
  "radius": 1000,
  "width": 12,
  "height": 12,
  "layers": {
    "perimeter": true,
    "streets": true,
    "building": true,
    "water": true,
    "green": true,
    "forest": true,
    "parking": true,
    "railway": false
  },
  "background_color": "#F2F4CB",
  "perimeter_color": "#cb2843",
  "streets_color": "#2F3737",
  "building_color": "#433633",
  "water_color": "#a8e1e6",
  "green_color": "#8BB174",
  "forest_color": "#64B96A",
  "parking_color": "#F2F4CB",
  "railway_color": "#2F3737"
}
```

**Response:**
```json
{
  "success": true,
  "image": "data:image/png;base64,...",
  "filename": "uuid.png"
}
```

### GET /download/{filename}
Download a previously generated map

## Running the Server

```bash
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

## Interactive API Documentation

Once the server is running, visit:
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

