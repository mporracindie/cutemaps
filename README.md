# Web Prettymaps

An interactive web application for generating beautiful map visualizations using the [prettymaps](https://github.com/marceloprates/prettymaps) library.

## Features

- 🗺️ Interactive map parameter controls
- 🎨 Customizable color schemes and styles
- 📍 Search for any location worldwide
- ⚡ Real-time map generation
- 💾 Download generated maps

## Tech Stack

- **Backend**: FastAPI (Python)
- **Frontend**: React with modern UI
- **Map Generation**: prettymaps library

## Setup

### Backend

```bash
cd backend
pip install -r requirements.txt
uvicorn main:app --reload
```

### Frontend

```bash
cd frontend
npm install
npm start
```

## Usage

1. Enter a location (address, place name, or coordinates)
2. Adjust map parameters (radius, style, colors, layers)
3. Click "Generate Map" to create your custom visualization
4. Download the generated map image

## Development

The application consists of:
- `backend/`: FastAPI server for map generation
- `frontend/`: React application for user interface

## License

MIT

