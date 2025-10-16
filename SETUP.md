# Setup Guide

## Prerequisites

Before you begin, ensure you have the following installed:

- **Python 3.8+**: [Download Python](https://www.python.org/downloads/)
- **Node.js 14+**: [Download Node.js](https://nodejs.org/)
- **pip**: Python package installer (usually comes with Python)
- **npm**: Node package manager (comes with Node.js)

## Quick Start

### Option 1: Automatic Setup (Recommended)

Run the provided start script:

```bash
chmod +x start.sh
./start.sh
```

This will:
- Create a Python virtual environment
- Install all backend dependencies
- Install all frontend dependencies
- Start both servers automatically

### Option 2: Manual Setup

#### Backend Setup

1. Navigate to the backend directory:
   ```bash
   cd backend
   ```

2. Create and activate a virtual environment:
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Start the FastAPI server:
   ```bash
   uvicorn main:app --reload --host 0.0.0.0 --port 8000
   ```

   The backend will be available at `http://localhost:8000`

#### Frontend Setup

1. Open a new terminal and navigate to the frontend directory:
   ```bash
   cd frontend
   ```

2. Install dependencies:
   ```bash
   npm install
   ```

3. Start the React development server:
   ```bash
   npm start
   ```

   The frontend will open automatically at `http://localhost:3000`

## Accessing the Application

- **Frontend UI**: http://localhost:3000
- **Backend API**: http://localhost:8000
- **API Documentation**: http://localhost:8000/docs (Swagger UI)

## Troubleshooting

### Backend Issues

**Issue**: `ModuleNotFoundError: No module named 'prettymaps'`

**Solution**: Make sure you've activated the virtual environment and installed dependencies:
```bash
cd backend
source venv/bin/activate
pip install -r requirements.txt
```

**Issue**: Port 8000 already in use

**Solution**: Either stop the process using port 8000 or change the port:
```bash
uvicorn main:app --reload --port 8001
```

### Frontend Issues

**Issue**: `npm: command not found`

**Solution**: Install Node.js from https://nodejs.org/

**Issue**: Port 3000 already in use

**Solution**: The React dev server will prompt you to use a different port. Press 'y' to accept.

### Map Generation Issues

**Issue**: "Error generating map: Could not geocode location"

**Solution**: Try using a more specific location name or coordinates in the format: "latitude, longitude"

**Issue**: Map takes a long time to generate

**Solution**: Try reducing the radius or the width/height parameters. Large maps require more processing time.

## Development

### Backend Development

The backend uses FastAPI with auto-reload enabled. Any changes to Python files will automatically restart the server.

API endpoints:
- `GET /`: Welcome message
- `GET /health`: Health check
- `GET /presets`: Get available map presets
- `POST /generate`: Generate a map (see API docs for request schema)
- `GET /download/{filename}`: Download a generated map

### Frontend Development

The frontend uses React with hot module replacement. Changes to React components will update in the browser automatically.

Environment variables:
- Create a `.env` file in the frontend directory
- Set `REACT_APP_API_URL` to your backend URL (default: http://localhost:8000)

## Building for Production

### Backend

```bash
cd backend
pip install -r requirements.txt
uvicorn main:app --host 0.0.0.0 --port 8000
```

### Frontend

```bash
cd frontend
npm run build
```

The optimized build will be in the `frontend/build` directory.

## Docker Deployment (Optional)

Coming soon...

## Features

- ✅ Interactive location search
- ✅ Adjustable map radius
- ✅ Customizable layer colors
- ✅ Toggle map layers (streets, buildings, water, parks, etc.)
- ✅ Multiple style presets
- ✅ Download generated maps
- ✅ Real-time preview
- ✅ Responsive design

## Credits

This project uses the amazing [prettymaps](https://github.com/marceloprates/prettymaps) library by Marcelo Prates.

