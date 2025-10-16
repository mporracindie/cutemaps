# Contributing to Prettymaps Web

Thank you for your interest in contributing! This document provides guidelines for contributing to the project.

## Getting Started

1. Fork the repository
2. Clone your fork: `git clone https://github.com/YOUR_USERNAME/web_prettymaps.git`
3. Create a new branch: `git checkout -b feature/your-feature-name`
4. Make your changes
5. Test your changes thoroughly
6. Commit your changes: `git commit -m "Add your commit message"`
7. Push to your fork: `git push origin feature/your-feature-name`
8. Create a Pull Request

## Development Guidelines

### Code Style

#### Python (Backend)
- Follow PEP 8 style guidelines
- Use type hints where possible
- Write docstrings for functions and classes
- Keep functions focused and small

#### JavaScript/React (Frontend)
- Use functional components with hooks
- Follow React best practices
- Use meaningful variable and function names
- Keep components focused and reusable

### Testing

Before submitting a PR:
- Test the backend API endpoints manually
- Test the frontend UI with different parameters
- Verify that map generation works with various locations
- Check responsive design on different screen sizes

### Commit Messages

Use clear, descriptive commit messages:
- Start with a verb (Add, Fix, Update, Remove, etc.)
- Keep the first line under 50 characters
- Add more details in the body if needed

Examples:
- `Add support for custom map styles`
- `Fix layer color picker not updating`
- `Update preset configurations`

## Adding New Features

### Adding a New Map Layer

1. **Backend (`backend/main.py`)**:
   - Add the layer to the `MapRequest` model's `layers` dict
   - Add the layer color to the model
   - Add layer configuration in the `generate_map` function

2. **Frontend (`frontend/src/App.js`)**:
   - Add the layer to the initial `layers` state
   - Add the layer color to the `layerColors` state
   - The UI will automatically pick up the new layer

### Adding a New Preset

Edit the `get_presets` function in `backend/main.py`:

```python
{
    "name": "my_preset",
    "description": "Description of my preset",
    "settings": {
        "location": "Example Location",
        "radius": 1000,
        # ... other settings
    }
}
```

### Adding New API Endpoints

1. Add the endpoint function in `backend/main.py`
2. Use FastAPI decorators (`@app.get`, `@app.post`, etc.)
3. Add request/response models if needed
4. Update `backend/README.md` with endpoint documentation

## Bug Reports

When reporting bugs, please include:
- Description of the bug
- Steps to reproduce
- Expected behavior
- Actual behavior
- Screenshots (if applicable)
- Browser/OS information
- Error messages or logs

## Feature Requests

When requesting features, please include:
- Clear description of the feature
- Use case / why it's needed
- Proposed implementation (if you have ideas)
- Examples or mockups (if applicable)

## Questions?

Feel free to open an issue for any questions about contributing!

## License

By contributing, you agree that your contributions will be licensed under the MIT License.

