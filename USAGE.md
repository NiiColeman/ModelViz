# ModelViz Usage Guide

## Getting Started

### Backend Setup

1. Navigate to the backend directory:
```bash
cd backend
```

2. Create a virtual environment (recommended):
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Start the backend server:
```bash
python -m app.main
# Or using uvicorn directly:
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

The API will be available at `http://localhost:8000`

### Frontend Setup

1. Navigate to the frontend directory:
```bash
cd frontend
```

2. Install dependencies:
```bash
npm install
```

3. Start the development server:
```bash
npm start
```

The application will open at `http://localhost:3000`

## Features

### 1. Model Selection

Choose from pre-built models:
- **Transformers**: BERT, GPT-2, T5, RoBERTa
- **ResNets**: ResNet18, ResNet34, ResNet50, ResNet101, ResNet152
- **ConvNets**: VGG11, VGG16, VGG19, AlexNet
- **GNNs**: GCN, GAT, GraphSAGE

### 2. Interactive Visualization

- Click on any layer to view detailed information
- Hover over layers to highlight them
- Scroll to explore large models
- Different colors for different layer types

### 3. Layer Details

View comprehensive information about each layer:
- Layer type and name
- Input/output shapes
- Parameter count
- Layer-specific configuration (kernel size, stride, etc.)

### 4. Real-time Updates

- Modify parameters interactively
- See immediate visual feedback
- Understand dimensional changes

## API Endpoints

### Get Available Models
```
GET /models/list
```

Returns a list of all available pre-built models.

### Analyze Built-in Model
```
GET /models/builtin/{model_type}?model_name={name}
```

Parameters:
- `model_type`: transformer, resnet, convnet, gnn
- `model_name`: specific model name (e.g., bert-base, resnet50)

### Upload Custom Model
```
POST /analyze
```

Upload a PyTorch model file (.pt or .pth) for analysis.

## Examples

### Testing Model Parsers

Run the test script to verify all parsers:
```bash
cd examples
python test_models.py
```

### Using the API Directly

```python
import requests

# Get ResNet50 architecture
response = requests.get('http://localhost:8000/models/builtin/resnet?model_name=resnet50')
model_data = response.json()

print(f"Model: {model_data['name']}")
print(f"Parameters: {model_data['total_params_readable']}")
print(f"Layers: {len(model_data['layers'])}")
```

## Visualization Guide

### Layer Colors

Different layer types are color-coded:
- **Blue**: Convolutional layers
- **Green**: Linear/Dense layers
- **Orange**: Attention layers
- **Purple**: Embedding layers
- **Teal**: Normalization layers
- **Red**: Pooling layers
- **Yellow**: Activation functions

### Model Types

#### Transformers
Displayed as a sequential flow showing:
- Embedding layers
- Multi-head attention blocks
- Feed-forward networks
- Layer normalization

#### CNNs/ResNets
Displayed as a vertical flow showing:
- Convolutional blocks
- Pooling layers
- Batch normalization
- Fully connected layers

#### GNNs
Displayed as a graph/circular layout showing:
- Graph convolution layers
- Message passing connections
- Aggregation operations

## Customization

### Adding New Models

1. Add the model configuration to the appropriate parser in `backend/app/parsers/`
2. Update the model list in `backend/app/main.py`
3. The frontend will automatically pick up new models

### Modifying Visualization

Edit the visualization logic in:
- `frontend/src/components/LayerVisualization.js` - Main visualization
- `frontend/src/App.css` - Styling

## Troubleshooting

### Backend Issues

- **Port already in use**: Change the port in `backend/app/main.py`
- **Module not found**: Ensure all dependencies are installed with `pip install -r requirements.txt`
- **CORS errors**: Check that CORS middleware is properly configured

### Frontend Issues

- **API connection failed**: Ensure backend is running on port 8000
- **Blank visualization**: Check browser console for errors
- **npm install fails**: Try deleting `node_modules` and `package-lock.json`, then reinstall

## Performance Tips

- Large models (100+ layers) may take longer to render
- Use the layer filtering feature for very deep networks
- The visualization updates automatically when you select different models

## Future Enhancements

- Export visualizations as images
- Compare multiple models side-by-side
- Training dynamics visualization
- Custom model upload support
- Parameter editing with validation
- More architecture types (RNNs, VAEs, GANs)
