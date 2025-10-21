from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Optional, Dict, Any
import torch
import io
from app.parsers.pytorch_parser import PyTorchParser
from app.parsers.transformer_parser import TransformerParser
from app.parsers.cnn_parser import CNNParser
from app.parsers.gnn_parser import GNNParser

app = FastAPI(title="ModelViz API", version="1.0.0")

# CORS middleware for frontend communication
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class ModelInfo(BaseModel):
    name: str
    type: str
    total_params: int
    layers: List[Dict[str, Any]]
    architecture: str

class ParameterUpdate(BaseModel):
    layer_index: int
    parameter: str
    value: Any

@app.get("/")
async def root():
    return {
        "message": "ModelViz API",
        "version": "1.0.0",
        "endpoints": ["/analyze", "/models/builtin", "/update-parameter"]
    }

@app.post("/analyze")
async def analyze_model(file: UploadFile = File(...)):
    """
    Analyze an uploaded PyTorch model file (.pt or .pth)
    """
    try:
        contents = await file.read()
        buffer = io.BytesIO(contents)

        # Load the model
        model = torch.load(buffer, map_location=torch.device('cpu'))

        # Parse the model
        parser = PyTorchParser()
        model_info = parser.parse(model)

        return model_info
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Error analyzing model: {str(e)}")

@app.get("/models/builtin/{model_type}")
async def get_builtin_model(model_type: str, model_name: Optional[str] = None):
    """
    Get analysis of built-in models
    Types: transformer, resnet, convnet, gnn
    """
    try:
        if model_type == "transformer":
            parser = TransformerParser()
            model_info = parser.get_builtin_model(model_name or "bert-base")
        elif model_type == "resnet":
            parser = CNNParser()
            model_info = parser.get_builtin_model(model_name or "resnet50")
        elif model_type == "convnet":
            parser = CNNParser()
            model_info = parser.get_builtin_model(model_name or "vgg16")
        elif model_type == "gnn":
            parser = GNNParser()
            model_info = parser.get_builtin_model(model_name or "gcn")
        else:
            raise HTTPException(status_code=400, detail=f"Unknown model type: {model_type}")

        return model_info
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Error loading model: {str(e)}")

@app.post("/update-parameter")
async def update_parameter(update: ParameterUpdate):
    """
    Simulate parameter updates and return new layer information
    """
    # This would typically recalculate dimensions based on parameter changes
    return {
        "status": "success",
        "layer_index": update.layer_index,
        "updated_parameter": update.parameter,
        "new_value": update.value
    }

@app.get("/models/list")
async def list_available_models():
    """
    List all available built-in models
    """
    return {
        "transformers": ["bert-base", "gpt2", "t5-small", "roberta-base"],
        "resnets": ["resnet18", "resnet34", "resnet50", "resnet101", "resnet152"],
        "convnets": ["vgg11", "vgg16", "vgg19", "alexnet"],
        "gnns": ["gcn", "gat", "graphsage"]
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
