import torch
import torch.nn as nn
from typing import Dict, Any, List, Tuple

class PyTorchParser:
    """Generic PyTorch model parser"""

    def parse(self, model: nn.Module) -> Dict[str, Any]:
        """
        Parse a PyTorch model and extract layer information
        """
        layers = []
        total_params = 0

        # Get model architecture type
        arch_type = self._detect_architecture(model)

        def register_hook(module, name, index):
            def hook(module, input, output):
                layer_info = {
                    "index": index,
                    "name": name,
                    "type": module.__class__.__name__,
                    "params": self._count_parameters(module),
                    "input_shape": self._get_shape(input),
                    "output_shape": self._get_shape(output),
                    "details": self._get_layer_details(module)
                }
                layers.append(layer_info)
            return hook

        # Register hooks for all layers
        hooks = []
        for idx, (name, module) in enumerate(model.named_modules()):
            if len(list(module.children())) == 0:  # Only leaf modules
                hook = module.register_forward_hook(register_hook(module, name, idx))
                hooks.append(hook)

        # Run a forward pass with dummy input
        try:
            dummy_input = self._create_dummy_input(model)
            with torch.no_grad():
                model.eval()
                _ = model(dummy_input)
        except Exception as e:
            print(f"Warning: Could not run forward pass: {e}")
            # Fall back to static analysis
            layers = self._static_parse(model)

        # Remove hooks
        for hook in hooks:
            hook.remove()

        # Calculate total parameters
        total_params = sum(p.numel() for p in model.parameters())

        return {
            "name": model.__class__.__name__,
            "type": arch_type,
            "total_params": total_params,
            "total_params_readable": self._format_params(total_params),
            "layers": layers,
            "architecture": arch_type
        }

    def _detect_architecture(self, model: nn.Module) -> str:
        """Detect the type of architecture"""
        model_name = model.__class__.__name__.lower()

        if any(x in model_name for x in ["transformer", "bert", "gpt", "t5", "roberta"]):
            return "transformer"
        elif any(x in model_name for x in ["resnet", "residual"]):
            return "resnet"
        elif any(x in model_name for x in ["conv", "vgg", "alexnet"]):
            return "convnet"
        elif any(x in model_name for x in ["gnn", "graph", "gcn", "gat"]):
            return "gnn"
        else:
            return "custom"

    def _create_dummy_input(self, model: nn.Module) -> torch.Tensor:
        """Create dummy input for the model"""
        # Try to infer input shape from first layer
        first_layer = next(model.modules())

        if hasattr(first_layer, 'in_features'):
            return torch.randn(1, first_layer.in_features)
        elif hasattr(first_layer, 'in_channels'):
            return torch.randn(1, first_layer.in_channels, 224, 224)
        else:
            # Default to image input
            return torch.randn(1, 3, 224, 224)

    def _count_parameters(self, module: nn.Module) -> int:
        """Count parameters in a module"""
        return sum(p.numel() for p in module.parameters())

    def _get_shape(self, tensor) -> List[int]:
        """Get shape from tensor or tuple of tensors"""
        if isinstance(tensor, torch.Tensor):
            return list(tensor.shape)
        elif isinstance(tensor, (tuple, list)) and len(tensor) > 0:
            if isinstance(tensor[0], torch.Tensor):
                return list(tensor[0].shape)
        return []

    def _get_layer_details(self, module: nn.Module) -> Dict[str, Any]:
        """Extract detailed information about a layer"""
        details = {}

        if isinstance(module, nn.Conv2d):
            details.update({
                "in_channels": module.in_channels,
                "out_channels": module.out_channels,
                "kernel_size": module.kernel_size,
                "stride": module.stride,
                "padding": module.padding
            })
        elif isinstance(module, nn.Linear):
            details.update({
                "in_features": module.in_features,
                "out_features": module.out_features,
                "bias": module.bias is not None
            })
        elif isinstance(module, nn.BatchNorm2d):
            details.update({
                "num_features": module.num_features,
                "eps": module.eps,
                "momentum": module.momentum
            })
        elif isinstance(module, nn.MaxPool2d) or isinstance(module, nn.AvgPool2d):
            details.update({
                "kernel_size": module.kernel_size,
                "stride": module.stride,
                "padding": module.padding
            })

        return details

    def _static_parse(self, model: nn.Module) -> List[Dict[str, Any]]:
        """Parse model structure without forward pass"""
        layers = []
        for idx, (name, module) in enumerate(model.named_modules()):
            if len(list(module.children())) == 0:
                layer_info = {
                    "index": idx,
                    "name": name,
                    "type": module.__class__.__name__,
                    "params": self._count_parameters(module),
                    "details": self._get_layer_details(module)
                }
                layers.append(layer_info)
        return layers

    def _format_params(self, params: int) -> str:
        """Format parameter count in readable form"""
        if params >= 1e9:
            return f"{params/1e9:.2f}B"
        elif params >= 1e6:
            return f"{params/1e6:.2f}M"
        elif params >= 1e3:
            return f"{params/1e3:.2f}K"
        else:
            return str(params)
