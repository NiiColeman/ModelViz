import torch
import torch.nn as nn
from transformers import AutoModel, AutoConfig
from typing import Dict, Any, List

class TransformerParser:
    """Parser for Transformer models"""

    def get_builtin_model(self, model_name: str) -> Dict[str, Any]:
        """
        Load and parse a pre-trained transformer model
        """
        try:
            # Load model configuration
            config = AutoConfig.from_pretrained(model_name)

            # Parse configuration
            layers = self._parse_transformer_config(config, model_name)

            total_params = self._estimate_params(config)

            return {
                "name": model_name,
                "type": "transformer",
                "total_params": total_params,
                "total_params_readable": self._format_params(total_params),
                "layers": layers,
                "architecture": "transformer",
                "config": {
                    "vocab_size": getattr(config, "vocab_size", None),
                    "hidden_size": getattr(config, "hidden_size", None),
                    "num_layers": getattr(config, "num_hidden_layers", None) or getattr(config, "num_layers", None),
                    "num_attention_heads": getattr(config, "num_attention_heads", None),
                    "intermediate_size": getattr(config, "intermediate_size", None),
                    "max_position_embeddings": getattr(config, "max_position_embeddings", None)
                }
            }
        except Exception as e:
            # Fall back to manual configuration
            return self._get_default_transformer_config(model_name)

    def _parse_transformer_config(self, config, model_name: str) -> List[Dict[str, Any]]:
        """Parse transformer configuration into layer information"""
        layers = []
        layer_idx = 0

        # Extract common attributes
        hidden_size = getattr(config, "hidden_size", 768)
        num_layers = getattr(config, "num_hidden_layers", None) or getattr(config, "num_layers", 12)
        num_heads = getattr(config, "num_attention_heads", 12)
        intermediate_size = getattr(config, "intermediate_size", 3072)
        vocab_size = getattr(config, "vocab_size", 30522)

        # Embedding layer
        layers.append({
            "index": layer_idx,
            "name": "embeddings",
            "type": "Embedding",
            "params": vocab_size * hidden_size,
            "input_shape": [1, "seq_len"],
            "output_shape": [1, "seq_len", hidden_size],
            "details": {
                "vocab_size": vocab_size,
                "embedding_dim": hidden_size
            }
        })
        layer_idx += 1

        # Position embeddings
        max_pos = getattr(config, "max_position_embeddings", 512)
        layers.append({
            "index": layer_idx,
            "name": "position_embeddings",
            "type": "Embedding",
            "params": max_pos * hidden_size,
            "input_shape": [1, "seq_len"],
            "output_shape": [1, "seq_len", hidden_size],
            "details": {
                "max_positions": max_pos,
                "embedding_dim": hidden_size
            }
        })
        layer_idx += 1

        # Transformer layers
        for i in range(num_layers):
            # Multi-head attention
            layers.append({
                "index": layer_idx,
                "name": f"encoder.layer.{i}.attention",
                "type": "MultiHeadAttention",
                "params": 4 * hidden_size * hidden_size,  # Q, K, V, O projections
                "input_shape": [1, "seq_len", hidden_size],
                "output_shape": [1, "seq_len", hidden_size],
                "details": {
                    "hidden_size": hidden_size,
                    "num_heads": num_heads,
                    "head_dim": hidden_size // num_heads
                }
            })
            layer_idx += 1

            # Feed-forward network
            layers.append({
                "index": layer_idx,
                "name": f"encoder.layer.{i}.intermediate",
                "type": "Linear",
                "params": hidden_size * intermediate_size,
                "input_shape": [1, "seq_len", hidden_size],
                "output_shape": [1, "seq_len", intermediate_size],
                "details": {
                    "in_features": hidden_size,
                    "out_features": intermediate_size
                }
            })
            layer_idx += 1

            layers.append({
                "index": layer_idx,
                "name": f"encoder.layer.{i}.output",
                "type": "Linear",
                "params": intermediate_size * hidden_size,
                "input_shape": [1, "seq_len", intermediate_size],
                "output_shape": [1, "seq_len", hidden_size],
                "details": {
                    "in_features": intermediate_size,
                    "out_features": hidden_size
                }
            })
            layer_idx += 1

            # Layer norms
            layers.append({
                "index": layer_idx,
                "name": f"encoder.layer.{i}.layernorm",
                "type": "LayerNorm",
                "params": 2 * hidden_size,
                "input_shape": [1, "seq_len", hidden_size],
                "output_shape": [1, "seq_len", hidden_size],
                "details": {
                    "normalized_shape": hidden_size
                }
            })
            layer_idx += 1

        return layers

    def _estimate_params(self, config) -> int:
        """Estimate total parameters for transformer model"""
        hidden_size = getattr(config, "hidden_size", 768)
        num_layers = getattr(config, "num_hidden_layers", None) or getattr(config, "num_layers", 12)
        intermediate_size = getattr(config, "intermediate_size", 3072)
        vocab_size = getattr(config, "vocab_size", 30522)
        max_pos = getattr(config, "max_position_embeddings", 512)

        # Embedding parameters
        embedding_params = vocab_size * hidden_size + max_pos * hidden_size

        # Attention parameters per layer (Q, K, V, O)
        attention_params_per_layer = 4 * hidden_size * hidden_size

        # FFN parameters per layer
        ffn_params_per_layer = hidden_size * intermediate_size + intermediate_size * hidden_size

        # Layer norm parameters per layer (2 layer norms)
        ln_params_per_layer = 4 * hidden_size

        # Total transformer layer params
        transformer_params = num_layers * (attention_params_per_layer + ffn_params_per_layer + ln_params_per_layer)

        return embedding_params + transformer_params

    def _get_default_transformer_config(self, model_name: str) -> Dict[str, Any]:
        """Get default configuration for common transformer models"""
        configs = {
            "bert-base": {
                "hidden_size": 768,
                "num_layers": 12,
                "num_heads": 12,
                "intermediate_size": 3072,
                "vocab_size": 30522
            },
            "gpt2": {
                "hidden_size": 768,
                "num_layers": 12,
                "num_heads": 12,
                "intermediate_size": 3072,
                "vocab_size": 50257
            },
            "t5-small": {
                "hidden_size": 512,
                "num_layers": 6,
                "num_heads": 8,
                "intermediate_size": 2048,
                "vocab_size": 32128
            }
        }

        config_data = configs.get(model_name, configs["bert-base"])

        # Create a simple config object
        class SimpleConfig:
            def __init__(self, **kwargs):
                for key, value in kwargs.items():
                    setattr(self, key, value)

        config = SimpleConfig(
            hidden_size=config_data["hidden_size"],
            num_hidden_layers=config_data["num_layers"],
            num_attention_heads=config_data["num_heads"],
            intermediate_size=config_data["intermediate_size"],
            vocab_size=config_data["vocab_size"],
            max_position_embeddings=512
        )

        layers = self._parse_transformer_config(config, model_name)
        total_params = self._estimate_params(config)

        return {
            "name": model_name,
            "type": "transformer",
            "total_params": total_params,
            "total_params_readable": self._format_params(total_params),
            "layers": layers,
            "architecture": "transformer",
            "config": config_data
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
