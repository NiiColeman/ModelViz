# Contributing to ModelViz

Thank you for your interest in contributing to ModelViz! This document provides guidelines and instructions for contributing.

## Development Setup

1. Fork the repository
2. Clone your fork: `git clone https://github.com/yourusername/ModelViz.git`
3. Create a new branch: `git checkout -b feature/your-feature-name`
4. Set up the development environment (see README.md)

## Project Structure

```
ModelViz/
├── backend/
│   ├── app/
│   │   ├── main.py              # FastAPI application
│   │   ├── parsers/             # Model parsers
│   │   │   ├── pytorch_parser.py
│   │   │   ├── transformer_parser.py
│   │   │   ├── cnn_parser.py
│   │   │   └── gnn_parser.py
│   │   └── models/              # Data models
│   └── requirements.txt
├── frontend/
│   ├── src/
│   │   ├── components/          # React components
│   │   │   ├── ModelSelector.js
│   │   │   ├── LayerVisualization.js
│   │   │   ├── LayerDetails.js
│   │   │   └── ModelStats.js
│   │   ├── App.js
│   │   └── index.js
│   └── package.json
└── examples/                    # Example scripts
```

## Adding New Model Parsers

To add support for a new model architecture:

1. Create a new parser in `backend/app/parsers/`:

```python
class NewModelParser:
    def get_builtin_model(self, model_name: str) -> Dict[str, Any]:
        # Implement model parsing logic
        pass
```

2. Add the parser to `backend/app/main.py`:

```python
from app.parsers.new_model_parser import NewModelParser

@app.get("/models/builtin/{model_type}")
async def get_builtin_model(model_type: str, model_name: Optional[str] = None):
    if model_type == "new_model":
        parser = NewModelParser()
        model_info = parser.get_builtin_model(model_name)
```

3. Update the frontend model list in `ModelSelector.js`

## Coding Standards

### Python (Backend)

- Follow PEP 8 style guide
- Use type hints where possible
- Add docstrings to functions and classes
- Keep functions focused and small

### JavaScript (Frontend)

- Use functional components with hooks
- Follow React best practices
- Use meaningful variable and function names
- Add comments for complex logic

## Testing

Before submitting a pull request:

1. Test the backend:
```bash
cd backend
python -m pytest
```

2. Test model parsers:
```bash
cd examples
python test_models.py
```

3. Test the frontend:
```bash
cd frontend
npm test
```

4. Manual testing:
   - Test each model type (transformer, resnet, convnet, gnn)
   - Verify layer selection and details display
   - Check responsive design

## Pull Request Process

1. Update documentation if needed
2. Add tests for new features
3. Ensure all tests pass
4. Update USAGE.md with new features
5. Create a pull request with a clear description

### PR Title Format

- `feat:` New feature
- `fix:` Bug fix
- `docs:` Documentation changes
- `style:` Code style changes
- `refactor:` Code refactoring
- `test:` Test additions or changes

Example: `feat: Add support for LSTM visualization`

## Feature Requests

We welcome feature requests! Please:

1. Check existing issues first
2. Provide clear use cases
3. Include examples if possible
4. Explain the expected behavior

## Bug Reports

When reporting bugs, include:

1. Steps to reproduce
2. Expected behavior
3. Actual behavior
4. Screenshots if applicable
5. Environment details (OS, Python version, Node version)

## Areas for Contribution

We especially welcome contributions in:

- New model architecture support (RNNs, VAEs, GANs)
- Visualization improvements
- Performance optimizations
- Mobile responsiveness
- Documentation
- Test coverage
- Accessibility features

## Code Review Process

1. All PRs require at least one review
2. Address review comments
3. Keep PRs focused and atomic
4. Squash commits before merging

## Questions?

Feel free to open an issue for questions or discussions!

## License

By contributing, you agree that your contributions will be licensed under the MIT License.
