# ModelViz - Deep Learning Model Visualizer

An interactive web application for visualizing deep learning model architectures. Supports Transformers, ResNets, ConvNets, and Graph Neural Networks (GNNs).

## Features

- **Interactive Visualization**: Explore model layers, dimensions, and parameters in real-time
- **Multi-Framework Support**: Works with PyTorch and TensorFlow models
- **Multiple Architectures**:
  - Transformers (BERT, GPT, T5, etc.)
  - Convolutional Networks (ResNet, VGG, etc.)
  - Graph Neural Networks (GCN, GAT, etc.)
  - Custom architectures
- **Real-time Updates**: Modify parameters and see changes instantly
- **Detailed Information**: View layer types, input/output shapes, parameter counts

## Project Structure

```
ModelViz/
├── backend/              # Python FastAPI backend
│   ├── app/
│   │   ├── parsers/     # Model parsers for different architectures
│   │   ├── models/      # Data models
│   │   └── api/         # API endpoints
│   └── requirements.txt
├── frontend/            # React frontend
│   ├── src/
│   │   ├── components/  # React components
│   │   ├── visualizers/ # Visualization components
│   │   └── utils/       # Utility functions
│   └── package.json
└── examples/            # Example models and notebooks
```

## Quick Start

### Backend Setup

```bash
cd backend
pip install -r requirements.txt
uvicorn app.main:app --reload
```

### Frontend Setup

```bash
cd frontend
npm install
npm start
```

## Usage

1. Start the backend server
2. Start the frontend development server
3. Upload a model or select from pre-built examples
4. Explore the interactive visualization
5. Adjust parameters and see real-time updates

## Supported Model Types

- **Transformers**: Attention mechanisms, encoder-decoder architectures
- **CNNs**: Convolutional layers, pooling, residual connections
- **ResNets**: Residual blocks, skip connections
- **GNNs**: Graph convolutions, message passing

## Technology Stack

- **Backend**: Python, FastAPI, PyTorch, TensorFlow
- **Frontend**: React, D3.js, Material-UI
- **Visualization**: D3.js, Cytoscape.js (for GNNs)

## License

MIT
