# Prettymaps Frontend

React-based frontend for the Prettymaps application.

## Features

- 🎨 Interactive parameter controls
- 🗺️ Real-time map preview
- 📍 Location search
- 🎭 Multiple style presets
- 🎨 Custom color pickers for each layer
- 💾 Download generated maps
- 📱 Responsive design

## Available Scripts

### `npm start`

Runs the app in development mode.
Open [http://localhost:3000](http://localhost:3000) to view it in your browser.

### `npm test`

Launches the test runner in interactive watch mode.

### `npm run build`

Builds the app for production to the `build` folder.

## Environment Variables

Create a `.env` file in the frontend directory:

```
REACT_APP_API_URL=http://localhost:8000
```

## Component Structure

- `App.js`: Main application component
- `App.css`: Styling for the application
- `index.js`: Entry point
- `index.css`: Global styles

## Customization

### Adding New Presets

Presets are fetched from the backend API. To add new presets, modify the `/presets` endpoint in the backend.

### Styling

The application uses a modern gradient design with:
- Primary colors: #667eea and #764ba2
- Clean, minimalist interface
- Smooth transitions and hover effects
- Responsive grid layout

## Browser Support

- Chrome (latest)
- Firefox (latest)
- Safari (latest)
- Edge (latest)

