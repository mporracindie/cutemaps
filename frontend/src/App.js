import React, { useState, useEffect } from 'react';
import axios from 'axios';
import './App.css';

const API_BASE_URL = process.env.REACT_APP_API_URL || 'http://localhost:8000';

function App() {
  const [location, setLocation] = useState('Stad van de Zon, Heerhugowaard, Netherlands');
  const [radius, setRadius] = useState(1000);
  const [width, setWidth] = useState(12);
  const [height, setHeight] = useState(12);
  const [dpi, setDpi] = useState(150);
  const [circle, setCircle] = useState(false);
  const [backgroundColor, setBackgroundColor] = useState('#F2F4CB');
  
  const [layers, setLayers] = useState({
    perimeter: true,
    streets: true,
    building: true,
    water: true,
    green: true,
    forest: true,
    parking: true,
    railway: true,
  });
  
  const [layerColors, setLayerColors] = useState({
    perimeter_color: '#cb2843',
    streets_color: '#2F3737',
    building_color: '#433633',
    water_color: '#a8e1e6',
    green_color: '#8BB174',
    forest_color: '#64B96A',
    parking_color: '#F2F4CB',
    railway_color: '#2F3737',
  });
  
  const [generatedImage, setGeneratedImage] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);
  const [presets, setPresets] = useState([]);
  const [selectedPreset, setSelectedPreset] = useState('default');
  const [gettingLocation, setGettingLocation] = useState(false);
  const [showSlowMessage, setShowSlowMessage] = useState(false);

  useEffect(() => {
    fetchPresets();
  }, []);

  const fetchPresets = async () => {
    try {
      const response = await axios.get(`${API_BASE_URL}/presets`);
      setPresets(response.data);
    } catch (err) {
      console.error('Error fetching presets:', err);
    }
  };

  const useMyLocation = () => {
    if (!navigator.geolocation) {
      setError('Geolocation is not supported by your browser');
      return;
    }

    setGettingLocation(true);
    setError(null);

    navigator.geolocation.getCurrentPosition(
      (position) => {
        const { latitude, longitude } = position.coords;
        setLocation(`${latitude}, ${longitude}`);
        setGettingLocation(false);
      },
      (error) => {
        setError(`Error getting location: ${error.message}`);
        setGettingLocation(false);
      }
    );
  };

  const applyPreset = (presetName) => {
    const preset = presets.find(p => p.name === presetName);
    if (preset) {
      const settings = preset.settings;
      setLocation(settings.location);
      setRadius(settings.radius);
      setWidth(settings.width);
      setHeight(settings.height);
      setDpi(settings.dpi || 150);
      setCircle(settings.circle || false);
      setBackgroundColor(settings.background_color);
      setLayers(settings.layers);
      setLayerColors({
        perimeter_color: settings.perimeter_color,
        streets_color: settings.streets_color,
        building_color: settings.building_color,
        water_color: settings.water_color,
        green_color: settings.green_color,
        forest_color: settings.forest_color,
        parking_color: settings.parking_color,
        railway_color: settings.railway_color,
      });
      setSelectedPreset(presetName);
    }
  };

  const pollTaskStatus = async (taskId) => {
    try {
      const response = await axios.get(`${API_BASE_URL}/status/${taskId}`);
      
      if (response.data.status === 'completed') {
        // Task completed, load the image
        const imageUrl = `${API_BASE_URL}${response.data.result.image_url}`;
        setGeneratedImage(imageUrl);
        setLoading(false);
        setShowSlowMessage(false);
        return true;
      } else if (response.data.status === 'failed') {
        setError(response.data.error || 'Error generating map. Please try again.');
        setLoading(false);
        setShowSlowMessage(false);
        return true;
      }
      
      // Still processing, continue polling
      return false;
    } catch (err) {
      setError(err.response?.data?.detail || 'Error checking task status. Please try again.');
      setLoading(false);
      setShowSlowMessage(false);
      return true;
    }
  };

  const generateMap = async () => {
    setLoading(true);
    setError(null);
    setShowSlowMessage(false);
    
    // Set a timer to show the "take a while" message after 5 seconds
    const slowMessageTimer = setTimeout(() => {
      setShowSlowMessage(true);
    }, 5000);
    
    try {
      // Start the background task
      const response = await axios.post(`${API_BASE_URL}/generate`, {
        location,
        radius,
        width,
        height,
        dpi,
        circle,
        layers,
        background_color: backgroundColor,
        ...layerColors,
      });
      
      const taskId = response.data.task_id;
      
      // Poll for task completion
      const pollInterval = setInterval(async () => {
        const completed = await pollTaskStatus(taskId);
        if (completed) {
          clearInterval(pollInterval);
          clearTimeout(slowMessageTimer);
        }
      }, 1000); // Poll every second
      
    } catch (err) {
      setError(err.response?.data?.detail || 'Error generating map. Please try again.');
      console.error('Error generating map:', err);
      setLoading(false);
      setShowSlowMessage(false);
      clearTimeout(slowMessageTimer);
    }
  };

  const downloadImage = () => {
    if (!generatedImage) return;
    
    const link = document.createElement('a');
    link.href = generatedImage;
    link.download = `prettymaps_${location.replace(/[^a-z0-9]/gi, '_')}.png`;
    link.click();
  };

  const toggleLayer = (layerName) => {
    setLayers(prev => ({
      ...prev,
      [layerName]: !prev[layerName]
    }));
  };

  const updateLayerColor = (colorName, value) => {
    setLayerColors(prev => ({
      ...prev,
      [colorName]: value
    }));
  };

  return (
    <div className="App">
      <header className="header">
        <h1>🗺️ <span className="gradient-text">Prettymaps</span></h1>
        <p>Create beautiful map visualizations</p>
      </header>

      <div className="container">
        <div className="controls-panel">
          <div className="controls-scrollable">
            <div className="section">
              <h2>🎨 Presets</h2>
              <div className="preset-buttons">
                {presets.map(preset => (
                  <button
                    key={preset.name}
                    className={`preset-btn ${selectedPreset === preset.name ? 'active' : ''}`}
                    onClick={() => applyPreset(preset.name)}
                    title={preset.description}
                  >
                    {preset.name}
                  </button>
                ))}
              </div>
            </div>

            <div className="section">
              <h2>📍 Location</h2>
              <input
                type="text"
                value={location}
                onChange={(e) => setLocation(e.target.value)}
                placeholder="Enter location..."
                className="input-text"
              />
              <button
                onClick={useMyLocation}
                disabled={gettingLocation}
                className="location-btn"
              >
                {gettingLocation ? '📍 Getting location...' : '📍 Use My Location'}
              </button>
            </div>

            <div className="section">
              <h2>⚙️ Parameters</h2>
              <div className="param-group">
                <label>
                  Radius: {radius}m
                  <input
                    type="range"
                    min="100"
                    max="3000"
                    step="100"
                    value={radius}
                    onChange={(e) => setRadius(Number(e.target.value))}
                    className="slider"
                  />
                </label>
              </div>
              <div className="param-group">
                <label>
                  Width: {width}
                  <input
                    type="range"
                    min="8"
                    max="20"
                    step="1"
                    value={width}
                    onChange={(e) => setWidth(Number(e.target.value))}
                    className="slider"
                  />
                </label>
              </div>
              <div className="param-group">
                <label>
                  Height: {height}
                  <input
                    type="range"
                    min="8"
                    max="20"
                    step="1"
                    value={height}
                    onChange={(e) => setHeight(Number(e.target.value))}
                    className="slider"
                  />
                </label>
              </div>
            <div className="param-group">
              <label>
                DPI (Quality): {dpi}
                <input
                  type="range"
                  min="72"
                  max="300"
                  step="1"
                  value={dpi}
                  onChange={(e) => setDpi(Number(e.target.value))}
                  className="slider"
                />
              </label>
              <small style={{color: '#666', fontSize: '0.85em'}}>
                Lower DPI = Faster generation
              </small>
            </div>
            <div className="param-group">
              <label className="checkbox-label" style={{marginBottom: '1rem'}}>
                <input
                  type="checkbox"
                  checked={circle}
                  onChange={(e) => setCircle(e.target.checked)}
                />
                <span>🔵 Circular Map</span>
              </label>
            </div>
            <div className="param-group">
              <label>
                Background Color
                <input
                  type="color"
                  value={backgroundColor}
                  onChange={(e) => setBackgroundColor(e.target.value)}
                  className="color-input"
                />
              </label>
            </div>
            </div>

            <div className="section">
              <h2>🗂️ Layers</h2>
              <div className="layers-grid">
                {Object.entries(layers).map(([layerName, isEnabled]) => (
                  <div key={layerName} className="layer-item">
                    <label className="checkbox-label">
                      <input
                        type="checkbox"
                        checked={isEnabled}
                        onChange={() => toggleLayer(layerName)}
                      />
                      <span>{layerName}</span>
                    </label>
                    {isEnabled && (
                      <input
                        type="color"
                        value={layerColors[`${layerName}_color`]}
                        onChange={(e) => updateLayerColor(`${layerName}_color`, e.target.value)}
                        className="color-input-small"
                      />
                    )}
                  </div>
                ))}
              </div>
            </div>
          </div>

          <div className="controls-footer">
            <button
              onClick={generateMap}
              disabled={loading || !location}
              className="generate-btn"
            >
              {loading ? 'Generating...' : '✨ Generate Map'}
            </button>
          </div>
        </div>

        <div className="preview-panel">
          <h2>Preview</h2>
          {error && (
            <div className="error-message">
              ⚠️ {error}
            </div>
          )}
          {loading && (
            <div className="loading">
              <div className="spinner"></div>
              <p>Generating your beautiful map...</p>
              {showSlowMessage && (
                <p className="slow-message">Yes.. sit down and relax, this might take a while</p>
              )}
            </div>
          )}
          {generatedImage && !loading && (
            <div className="image-container">
              <img src={generatedImage} alt="Generated map" />
              <button onClick={downloadImage} className="download-btn">
                💾 Download Map
              </button>
            </div>
          )}
          {!generatedImage && !loading && !error && (
            <div className="placeholder">
              <div className="placeholder-icon">🗺️</div>
              <p>Your generated map will appear here</p>
              <p className="placeholder-hint">Adjust the parameters and click "Generate Map"</p>
            </div>
          )}
        </div>
      </div>
    </div>
  );
}

export default App;

