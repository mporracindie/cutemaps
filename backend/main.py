from fastapi import FastAPI, HTTPException, BackgroundTasks
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from pydantic import BaseModel
from typing import Optional, Dict, List
import matplotlib.pyplot as plt
from prettymaps import plot
import io
import base64
from pathlib import Path
import uuid
import os
import hashlib
import json
from datetime import datetime
import time
import logging

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S'
)
logger = logging.getLogger(__name__)

# Suppress verbose matplotlib font warnings
logging.getLogger('matplotlib.font_manager').setLevel(logging.ERROR)

# Suppress pandas FutureWarnings (from prettymaps/osmnx)
import warnings
warnings.filterwarnings('ignore', category=FutureWarning)

app = FastAPI(title="Prettymaps API")

# Enable CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, specify your frontend URL
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Create directory for generated maps
GENERATED_MAPS_DIR = Path("generated_maps")
GENERATED_MAPS_DIR.mkdir(exist_ok=True)

# Task status tracking
task_status = {}  # {task_id: {"status": "pending|processing|completed|failed", "result": {...}, "error": str}}


@app.on_event("startup")
async def startup_event():
    """Log startup information"""
    logger.info("=" * 60)
    logger.info("Prettymaps API Server Starting...")
    logger.info(f"Generated maps directory: {GENERATED_MAPS_DIR.absolute()}")
    logger.info(f"Logging level: {logging.getLevelName(logging.INFO)}")
    logger.info("Font warnings: Suppressed")
    logger.info("=" * 60)


class MapRequest(BaseModel):
    location: str
    radius: Optional[int] = 1000
    width: Optional[int] = 12
    height: Optional[int] = 12
    dpi: Optional[int] = 150  # Default DPI for faster rendering
    circle: Optional[bool] = False  # Enable circular shaped maps
    
    # Layer visibility
    layers: Optional[Dict[str, bool]] = {
        "perimeter": True,
        "streets": True,
        "building": True,
        "water": True,
        "green": True,
        "forest": True,
        "parking": True,
        "railway": False,
    }
    
    # Style parameters
    background_color: Optional[str] = "#F2F4CB"
    
    # Layer colors
    perimeter_color: Optional[str] = "#cb2843"
    streets_color: Optional[str] = "#2F3737"
    building_color: Optional[str] = "#433633"
    water_color: Optional[str] = "#a8e1e6"
    green_color: Optional[str] = "#8BB174"
    forest_color: Optional[str] = "#64B96A"
    parking_color: Optional[str] = "#F2F4CB"
    railway_color: Optional[str] = "#2F3737"
    
    # Style preset
    preset: Optional[str] = "default"


class PresetResponse(BaseModel):
    name: str
    description: str
    settings: MapRequest


def get_request_hash(request: MapRequest) -> str:
    """Create a unique hash for request parameters to enable caching"""
    params = request.model_dump()  # Updated from .dict() to fix Pydantic v2 deprecation
    # Sort keys for consistent hashing
    params_str = json.dumps(params, sort_keys=True)
    return hashlib.md5(params_str.encode()).hexdigest()


def generate_map_task(request: MapRequest, task_id: str):
    """Background task to generate a map"""
    start_time = time.time()
    logger.info(f"[Task {task_id[:8]}] Starting map generation for location: {request.location}")
    
    try:
        task_status[task_id] = {"status": "processing", "result": None, "error": None}
        
        # Check if we have a cached version
        cache_check_start = time.time()
        request_hash = get_request_hash(request)
        cached_filepath = GENERATED_MAPS_DIR / f"{request_hash}.png"
        
        if cached_filepath.exists():
            cache_check_time = time.time() - cache_check_start
            logger.info(f"[Task {task_id[:8]}] ✓ Cache hit! Served in {cache_check_time:.3f}s")
            # Serve cached version
            task_status[task_id] = {
                "status": "completed",
                "result": {
                    "success": True,
                    "image_url": f"/download/{request_hash}.png",
                    "filename": f"{request_hash}.png",
                    "cached": True
                },
                "error": None
            }
            return
        
        logger.info(f"[Task {task_id[:8]}] Cache miss, generating new map...")
        
        # Create figure with specified size
        fig_start = time.time()
        fig, ax = plt.subplots(figsize=(request.width, request.height))
        fig_time = time.time() - fig_start
        logger.info(f"[Task {task_id[:8]}] Figure created in {fig_time:.3f}s")
        
        # Build layers dictionary based on enabled layers and colors
        layers_start = time.time()
        layers = {}
        
        if request.layers.get("perimeter"):
            layers["perimeter"] = {"fill": False, "lw": 0, "zorder": 0}
        
        if request.layers.get("streets"):
            layers["streets"] = {
                "width": {
                    "motorway": 5,
                    "trunk": 5,
                    "primary": 4.5,
                    "secondary": 4,
                    "tertiary": 3.5,
                    "residential": 3,
                },
                "circle": False,
                "fc": request.streets_color,
                "ec": "#2F3737",
                "alpha": 1,
                "zorder": 3,
            }
        
        if request.layers.get("building"):
            layers["building"] = {
                "tags": {"building": True},
                "union": False,
                "fc": request.building_color,
                "ec": "#2F3737",
                "lw": 0.5,
                "zorder": 4,
            }
        
        if request.layers.get("water"):
            layers["water"] = {
                "tags": {"natural": ["water", "bay"]},
                "fc": request.water_color,
                "ec": "#2F3737",
                "lw": 1,
                "zorder": 2,
            }
        
        if request.layers.get("green"):
            layers["green"] = {
                "tags": {
                    "landuse": ["grass", "orchard"],
                    "natural": ["island", "wood"],
                    "leisure": ["park", "garden", "golf_course", "pitch", "playground"],
                },
                "fc": request.green_color,
                "ec": "#2F3737",
                "lw": 1,
                "zorder": 1,
            }
        
        if request.layers.get("forest"):
            layers["forest"] = {
                "tags": {"landuse": "forest"},
                "fc": request.forest_color,
                "ec": "#2F3737",
                "lw": 1,
                "zorder": 1,
            }
        
        if request.layers.get("parking"):
            layers["parking"] = {
                "tags": {"amenity": "parking", "highway": "pedestrian", "man_made": "pier"},
                "fc": request.parking_color,
                "ec": "#2F3737",
                "lw": 1,
                "zorder": 3,
            }
        
        if request.layers.get("railway"):
            layers["railway"] = {
                "tags": {"railway": True},
                "fc": request.railway_color,
                "ec": request.railway_color,
                "lw": 2,
                "zorder": 3,
            }
        
        layers_time = time.time() - layers_start
        enabled_layers = [k for k, v in request.layers.items() if v]
        logger.info(f"[Task {task_id[:8]}] Built {len(enabled_layers)} layers in {layers_time:.3f}s: {', '.join(enabled_layers)}")
        
        # Generate the map (this is the slowest part - fetches OSM data)
        plot_start = time.time()
        logger.info(f"[Task {task_id[:8]}] Fetching OSM data and rendering map (radius={request.radius}m, dpi={request.dpi}, circle={request.circle})...")
        plot(
            request.location,
            radius=request.radius,
            ax=ax,
            layers=layers,
            circle=request.circle,  # Enable circular shaped maps
            style={
                "background": {"fc": request.background_color},
                "perimeter": {"fill": False, "lw": 0, "zorder": 0},
            },
            credit=False  # Remove contributor credits from the map
        )
        plot_time = time.time() - plot_start
        logger.info(f"[Task {task_id[:8]}] ✓ Map plotted in {plot_time:.3f}s")
        
        # Save with hash-based filename for caching
        save_start = time.time()
        filepath = cached_filepath
        
        plt.savefig(
            filepath,
            dpi=request.dpi,  # Use configurable DPI
            bbox_inches='tight',
            pad_inches=0.1,
            facecolor=request.background_color
        )
        plt.close(fig)
        save_time = time.time() - save_start
        logger.info(f"[Task {task_id[:8]}] Image saved in {save_time:.3f}s (DPI: {request.dpi})")
        
        # Calculate total time
        total_time = time.time() - start_time
        logger.info(f"[Task {task_id[:8]}] ✓ COMPLETED in {total_time:.3f}s total (plot: {plot_time:.3f}s, save: {save_time:.3f}s)")
        
        # Update task status with result
        task_status[task_id] = {
            "status": "completed",
            "result": {
            "success": True,
                "image_url": f"/download/{request_hash}.png",
                "filename": f"{request_hash}.png",
                "cached": False
            },
            "error": None
        }
        
    except Exception as e:
        error_time = time.time() - start_time
        logger.error(f"[Task {task_id[:8]}] ✗ FAILED after {error_time:.3f}s: {str(e)}", exc_info=True)
        task_status[task_id] = {
            "status": "failed",
            "result": None,
            "error": str(e)
        }
        # Clean up figure if it exists
        plt.close('all')


@app.get("/")
async def root():
    return {
        "message": "Welcome to Prettymaps API",
        "endpoints": {
            "/generate": "POST - Generate a map (async with background tasks)",
            "/status/{task_id}": "GET - Check task status",
            "/presets": "GET - Get available presets",
            "/health": "GET - Health check"
        }
    }


@app.get("/health")
async def health():
    return {"status": "healthy"}


@app.get("/presets", response_model=List[PresetResponse])
async def get_presets():
    """Get available map style presets"""
    presets = [
        {
            "name": "default",
            "description": "Classic colorful style",
            "settings": {
                "location": "Central Park, New York",
                "radius": 1000,
                "width": 12,
                "height": 12,
                "dpi": 150,
                "circle": False,
                "layers": {
                    "perimeter": True,
                    "streets": True,
                    "building": True,
                    "water": True,
                    "green": True,
                    "forest": True,
                    "parking": True,
                    "railway": False,
                },
                "background_color": "#F2F4CB",
                "perimeter_color": "#cb2843",
                "streets_color": "#2F3737",
                "building_color": "#433633",
                "water_color": "#a8e1e6",
                "green_color": "#8BB174",
                "forest_color": "#64B96A",
                "parking_color": "#F2F4CB",
                "railway_color": "#2F3737",
                "preset": "default"
            }
        },
        {
            "name": "minimal",
            "description": "Minimalist black and white",
            "settings": {
                "location": "Times Square, New York",
                "radius": 800,
                "width": 12,
                "height": 12,
                "dpi": 150,
                "circle": False,
                "layers": {
                    "perimeter": False,
                    "streets": True,
                    "building": True,
                    "water": False,
                    "green": False,
                    "forest": False,
                    "parking": False,
                    "railway": False,
                },
                "background_color": "#FFFFFF",
                "perimeter_color": "#000000",
                "streets_color": "#333333",
                "building_color": "#000000",
                "water_color": "#CCCCCC",
                "green_color": "#EEEEEE",
                "forest_color": "#DDDDDD",
                "parking_color": "#FFFFFF",
                "railway_color": "#666666",
                "preset": "minimal"
            }
        },
        {
            "name": "vibrant",
            "description": "Bold and vibrant colors",
            "settings": {
                "location": "Shibuya, Tokyo",
                "radius": 1000,
                "width": 12,
                "height": 12,
                "dpi": 150,
                "circle": False,
                "layers": {
                    "perimeter": True,
                    "streets": True,
                    "building": True,
                    "water": True,
                    "green": True,
                    "forest": True,
                    "parking": True,
                    "railway": True,
                },
                "background_color": "#FFF5E1",
                "perimeter_color": "#FF1493",
                "streets_color": "#4169E1",
                "building_color": "#FF6347",
                "water_color": "#00CED1",
                "green_color": "#32CD32",
                "forest_color": "#228B22",
                "parking_color": "#DDA0DD",
                "railway_color": "#8B4513",
                "preset": "vibrant"
            }
        },
        {
            "name": "ocean",
            "description": "Cool ocean-inspired palette",
            "settings": {
                "location": "Santa Monica, California",
                "radius": 1200,
                "width": 12,
                "height": 12,
                "dpi": 150,
                "circle": False,
                "layers": {
                    "perimeter": True,
                    "streets": True,
                    "building": True,
                    "water": True,
                    "green": True,
                    "forest": True,
                    "parking": True,
                    "railway": False,
                },
                "background_color": "#E0F7FA",
                "perimeter_color": "#006064",
                "streets_color": "#00838F",
                "building_color": "#0097A7",
                "water_color": "#00BCD4",
                "green_color": "#4DD0E1",
                "forest_color": "#26C6DA",
                "parking_color": "#B2EBF2",
                "railway_color": "#00ACC1",
                "preset": "ocean"
            }
        }
    ]
    return presets


@app.post("/generate")
async def generate_map(request: MapRequest, background_tasks: BackgroundTasks):
    """Generate a map based on the provided parameters (async with background tasks)"""
    # Generate unique task ID
    task_id = str(uuid.uuid4())
    
    logger.info(f"[Task {task_id[:8]}] New request received for location: {request.location}")
    
    # Initialize task status
    task_status[task_id] = {"status": "pending", "result": None, "error": None}
    
    # Add background task
    background_tasks.add_task(generate_map_task, request, task_id)
    
    logger.info(f"[Task {task_id[:8]}] Task queued for background processing")
    
    return {
        "task_id": task_id,
        "status": "pending",
        "message": "Map generation started. Use /status/{task_id} to check progress."
    }


@app.get("/status/{task_id}")
async def get_task_status(task_id: str):
    """Check the status of a map generation task"""
    if task_id not in task_status:
        raise HTTPException(status_code=404, detail="Task not found")
    
    status_info = task_status[task_id]
    
    if status_info["status"] == "completed":
        return {
            "status": "completed",
            "result": status_info["result"]
        }
    elif status_info["status"] == "failed":
        return {
            "status": "failed",
            "error": status_info["error"]
        }
    else:
        return {
            "status": status_info["status"]
        }


@app.get("/download/{filename}")
async def download_map(filename: str):
    """Download a generated map"""
    filepath = GENERATED_MAPS_DIR / filename
    if not filepath.exists():
        raise HTTPException(status_code=404, detail="Map not found")
    return FileResponse(filepath, media_type="image/png", filename=filename)


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)

