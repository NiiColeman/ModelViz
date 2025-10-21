import torch
import torch.nn as nn
import torchvision.models as models
from typing import Dict, Any, List

class CNNParser:
    """Parser for CNN models (ResNet, VGG, etc.)"""

    def get_builtin_model(self, model_name: str) -> Dict[str, Any]:
        """
        Load and parse a pre-trained CNN model
        """
        try:
            # Load model
            if model_name == "resnet18":
                model = models.resnet18(weights=None)
            elif model_name == "resnet34":
                model = models.resnet34(weights=None)
            elif model_name == "resnet50":
                model = models.resnet50(weights=None)
            elif model_name == "resnet101":
                model = models.resnet101(weights=None)
            elif model_name == "resnet152":
                model = models.resnet152(weights=None)
            elif model_name == "vgg11":
                model = models.vgg11(weights=None)
            elif model_name == "vgg16":
                model = models.vgg16(weights=None)
            elif model_name == "vgg19":
                model = models.vgg19(weights=None)
            elif model_name == "alexnet":
                model = models.alexnet(weights=None)
            else:
                return self._get_default_cnn_config(model_name)

            # Parse the model
            layers = self._parse_cnn_model(model, model_name)
            total_params = sum(p.numel() for p in model.parameters())

            arch_type = "resnet" if "resnet" in model_name else "convnet"

            return {
                "name": model_name,
                "type": arch_type,
                "total_params": total_params,
                "total_params_readable": self._format_params(total_params),
                "layers": layers,
                "architecture": arch_type
            }
        except Exception as e:
            print(f"Error loading model: {e}")
            return self._get_default_cnn_config(model_name)

    def _parse_cnn_model(self, model: nn.Module, model_name: str) -> List[Dict[str, Any]]:
        """Parse CNN model structure"""
        layers = []
        current_shape = [1, 3, 224, 224]  # Default input shape
        layer_idx = 0

        for name, module in model.named_modules():
            if len(list(module.children())) == 0:  # Only leaf modules
                layer_info = {
                    "index": layer_idx,
                    "name": name or f"layer_{layer_idx}",
                    "type": module.__class__.__name__,
                    "params": sum(p.numel() for p in module.parameters()),
                }

                # Add layer-specific details
                if isinstance(module, nn.Conv2d):
                    output_shape = self._calculate_conv_output(current_shape, module)
                    layer_info.update({
                        "input_shape": current_shape.copy(),
                        "output_shape": output_shape,
                        "details": {
                            "in_channels": module.in_channels,
                            "out_channels": module.out_channels,
                            "kernel_size": module.kernel_size,
                            "stride": module.stride,
                            "padding": module.padding,
                            "dilation": module.dilation
                        }
                    })
                    current_shape = output_shape

                elif isinstance(module, nn.Linear):
                    if len(current_shape) > 2:
                        # Flatten before linear
                        current_shape = [current_shape[0], -1]
                    output_shape = [current_shape[0], module.out_features]
                    layer_info.update({
                        "input_shape": current_shape.copy(),
                        "output_shape": output_shape,
                        "details": {
                            "in_features": module.in_features,
                            "out_features": module.out_features,
                            "bias": module.bias is not None
                        }
                    })
                    current_shape = output_shape

                elif isinstance(module, (nn.MaxPool2d, nn.AvgPool2d)):
                    output_shape = self._calculate_pool_output(current_shape, module)
                    layer_info.update({
                        "input_shape": current_shape.copy(),
                        "output_shape": output_shape,
                        "details": {
                            "kernel_size": module.kernel_size,
                            "stride": module.stride,
                            "padding": module.padding
                        }
                    })
                    current_shape = output_shape

                elif isinstance(module, nn.BatchNorm2d):
                    layer_info.update({
                        "input_shape": current_shape.copy(),
                        "output_shape": current_shape.copy(),
                        "details": {
                            "num_features": module.num_features,
                            "eps": module.eps,
                            "momentum": module.momentum
                        }
                    })

                elif isinstance(module, nn.ReLU):
                    layer_info.update({
                        "input_shape": current_shape.copy(),
                        "output_shape": current_shape.copy(),
                        "details": {}
                    })

                elif isinstance(module, nn.Dropout):
                    layer_info.update({
                        "input_shape": current_shape.copy(),
                        "output_shape": current_shape.copy(),
                        "details": {
                            "p": module.p
                        }
                    })

                else:
                    layer_info.update({
                        "input_shape": current_shape.copy(),
                        "output_shape": current_shape.copy(),
                        "details": {}
                    })

                layers.append(layer_info)
                layer_idx += 1

        return layers

    def _calculate_conv_output(self, input_shape: List[int], conv: nn.Conv2d) -> List[int]:
        """Calculate output shape for convolution layer"""
        batch_size = input_shape[0]
        h_in = input_shape[2] if len(input_shape) > 2 else 224
        w_in = input_shape[3] if len(input_shape) > 3 else 224

        kernel_size = conv.kernel_size if isinstance(conv.kernel_size, tuple) else (conv.kernel_size, conv.kernel_size)
        stride = conv.stride if isinstance(conv.stride, tuple) else (conv.stride, conv.stride)
        padding = conv.padding if isinstance(conv.padding, tuple) else (conv.padding, conv.padding)
        dilation = conv.dilation if isinstance(conv.dilation, tuple) else (conv.dilation, conv.dilation)

        h_out = (h_in + 2 * padding[0] - dilation[0] * (kernel_size[0] - 1) - 1) // stride[0] + 1
        w_out = (w_in + 2 * padding[1] - dilation[1] * (kernel_size[1] - 1) - 1) // stride[1] + 1

        return [batch_size, conv.out_channels, h_out, w_out]

    def _calculate_pool_output(self, input_shape: List[int], pool) -> List[int]:
        """Calculate output shape for pooling layer"""
        batch_size = input_shape[0]
        channels = input_shape[1] if len(input_shape) > 1 else 64
        h_in = input_shape[2] if len(input_shape) > 2 else 224
        w_in = input_shape[3] if len(input_shape) > 3 else 224

        kernel_size = pool.kernel_size if isinstance(pool.kernel_size, tuple) else (pool.kernel_size, pool.kernel_size)
        stride = pool.stride if pool.stride else kernel_size
        stride = stride if isinstance(stride, tuple) else (stride, stride)
        padding = pool.padding if isinstance(pool.padding, tuple) else (pool.padding, pool.padding)

        h_out = (h_in + 2 * padding[0] - kernel_size[0]) // stride[0] + 1
        w_out = (w_in + 2 * padding[1] - kernel_size[1]) // stride[1] + 1

        return [batch_size, channels, h_out, w_out]

    def _get_default_cnn_config(self, model_name: str) -> Dict[str, Any]:
        """Get default configuration for CNN models"""
        return {
            "name": model_name,
            "type": "convnet",
            "total_params": 0,
            "total_params_readable": "0",
            "layers": [],
            "architecture": "convnet"
        }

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
