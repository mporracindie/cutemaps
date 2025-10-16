# Quick Start Guide

Get up and running with Prettymaps Web in just a few minutes!

## Prerequisites

- Python 3.8 or higher
- Node.js 14 or higher
- Internet connection (for downloading map data)

## Installation & Setup

### 1. Clone or Download

If you haven't already, navigate to the project directory:
```bash
cd /Users/marcoporracin/Desktop/repos/personal/web_prettymaps
```

### 2. Quick Start (Recommended)

Run the automatic startup script:

```bash
chmod +x start.sh
./start.sh
```

This will:
- Install all Python dependencies in a virtual environment
- Install all Node.js dependencies
- Start both the backend (port 8000) and frontend (port 3000)

### 3. Access the Application

Open your browser and go to:
- **Frontend**: http://localhost:3000
- **Backend API**: http://localhost:8000/docs

## First Map

1. **Enter a location**: Type any address or place name (e.g., "Central Park, New York")
2. **Choose a preset**: Click on a preset like "default" or "vibrant"
3. **Adjust parameters**: Use the sliders to change radius, size, etc.
4. **Customize colors**: Click on the color pickers to change layer colors
5. **Generate**: Click the "✨ Generate Map" button
6. **Download**: Once generated, click "💾 Download Map" to save it

## Example Locations to Try

- **New York**: "Times Square, New York" or "Central Park, New York"
- **Paris**: "Eiffel Tower, Paris" or "Arc de Triomphe, Paris"
- **Tokyo**: "Shibuya Crossing, Tokyo" or "Tokyo Tower, Tokyo"
- **London**: "Big Ben, London" or "Hyde Park, London"
- **San Francisco**: "Golden Gate Bridge, San Francisco"
- **Barcelona**: "Sagrada Familia, Barcelona"

## Tips for Best Results

### Location Input
- Use specific landmarks or addresses
- Include city and country for better results
- You can also use coordinates: "40.7580, -73.9855"

### Radius Settings
- **Small (100-500m)**: Detailed neighborhood views
- **Medium (500-1500m)**: District or area views  
- **Large (1500-3000m)**: City overview

### Layer Combinations
- **Minimal**: Enable only streets + buildings
- **Natural**: Enable water + green + forest
- **Complete**: Enable all layers for maximum detail

### Performance
- Larger radius and image size = longer generation time
- First generation might take longer (downloads map data)
- Subsequent generations of the same area are faster

## Troubleshooting

### "Error generating map"
- Check your internet connection
- Try a more specific location name
- Reduce the radius size

### Backend won't start
```bash
cd backend
source venv/bin/activate
pip install -r requirements.txt
```

### Frontend won't start
```bash
cd frontend
npm install
```

## Next Steps

- Check out `SETUP.md` for detailed setup instructions
- Read `README.md` for full feature list
- Explore the API documentation at http://localhost:8000/docs
- Try creating custom presets by modifying `backend/main.py`

## Using Docker (Alternative)

If you prefer using Docker:

```bash
docker-compose up
```

This will start both services in containers.

Enjoy creating beautiful maps! 🗺️✨

