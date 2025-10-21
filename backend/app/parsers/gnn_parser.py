from typing import Dict, Any, List

class GNNParser:
    """Parser for Graph Neural Network models"""

    def get_builtin_model(self, model_name: str) -> Dict[str, Any]:
        """
        Get configuration for GNN models
        """
        if model_name == "gcn":
            return self._get_gcn_config()
        elif model_name == "gat":
            return self._get_gat_config()
        elif model_name == "graphsage":
            return self._get_graphsage_config()
        else:
            return self._get_gcn_config()  # Default to GCN

    def _get_gcn_config(self) -> Dict[str, Any]:
        """Graph Convolutional Network configuration"""
        hidden_dim = 64
        num_layers = 3
        input_dim = 128
        output_dim = 10

        layers = []

        # Input layer
        layers.append({
            "index": 0,
            "name": "gcn_layer_0",
            "type": "GCNConv",
            "params": input_dim * hidden_dim,
            "input_shape": ["num_nodes", input_dim],
            "output_shape": ["num_nodes", hidden_dim],
            "details": {
                "in_channels": input_dim,
                "out_channels": hidden_dim,
                "aggregation": "mean"
            }
        })

        # Hidden layers
        for i in range(1, num_layers - 1):
            layers.append({
                "index": i,
                "name": f"gcn_layer_{i}",
                "type": "GCNConv",
                "params": hidden_dim * hidden_dim,
                "input_shape": ["num_nodes", hidden_dim],
                "output_shape": ["num_nodes", hidden_dim],
                "details": {
                    "in_channels": hidden_dim,
                    "out_channels": hidden_dim,
                    "aggregation": "mean"
                }
            })

        # Output layer
        layers.append({
            "index": num_layers - 1,
            "name": f"gcn_layer_{num_layers - 1}",
            "type": "GCNConv",
            "params": hidden_dim * output_dim,
            "input_shape": ["num_nodes", hidden_dim],
            "output_shape": ["num_nodes", output_dim],
            "details": {
                "in_channels": hidden_dim,
                "out_channels": output_dim,
                "aggregation": "mean"
            }
        })

        total_params = input_dim * hidden_dim + (num_layers - 2) * hidden_dim * hidden_dim + hidden_dim * output_dim

        return {
            "name": "gcn",
            "type": "gnn",
            "total_params": total_params,
            "total_params_readable": self._format_params(total_params),
            "layers": layers,
            "architecture": "gnn",
            "config": {
                "input_dim": input_dim,
                "hidden_dim": hidden_dim,
                "output_dim": output_dim,
                "num_layers": num_layers
            }
        }

    def _get_gat_config(self) -> Dict[str, Any]:
        """Graph Attention Network configuration"""
        hidden_dim = 64
        num_layers = 3
        num_heads = 4
        input_dim = 128
        output_dim = 10

        layers = []

        # Input layer
        layers.append({
            "index": 0,
            "name": "gat_layer_0",
            "type": "GATConv",
            "params": input_dim * hidden_dim * num_heads,
            "input_shape": ["num_nodes", input_dim],
            "output_shape": ["num_nodes", hidden_dim * num_heads],
            "details": {
                "in_channels": input_dim,
                "out_channels": hidden_dim,
                "num_heads": num_heads,
                "concat": True
            }
        })

        # Hidden layers
        for i in range(1, num_layers - 1):
            layers.append({
                "index": i,
                "name": f"gat_layer_{i}",
                "type": "GATConv",
                "params": hidden_dim * num_heads * hidden_dim * num_heads,
                "input_shape": ["num_nodes", hidden_dim * num_heads],
                "output_shape": ["num_nodes", hidden_dim * num_heads],
                "details": {
                    "in_channels": hidden_dim * num_heads,
                    "out_channels": hidden_dim,
                    "num_heads": num_heads,
                    "concat": True
                }
            })

        # Output layer
        layers.append({
            "index": num_layers - 1,
            "name": f"gat_layer_{num_layers - 1}",
            "type": "GATConv",
            "params": hidden_dim * num_heads * output_dim,
            "input_shape": ["num_nodes", hidden_dim * num_heads],
            "output_shape": ["num_nodes", output_dim],
            "details": {
                "in_channels": hidden_dim * num_heads,
                "out_channels": output_dim,
                "num_heads": 1,
                "concat": False
            }
        })

        total_params = input_dim * hidden_dim * num_heads + (num_layers - 2) * (hidden_dim * num_heads) ** 2 + hidden_dim * num_heads * output_dim

        return {
            "name": "gat",
            "type": "gnn",
            "total_params": total_params,
            "total_params_readable": self._format_params(total_params),
            "layers": layers,
            "architecture": "gnn",
            "config": {
                "input_dim": input_dim,
                "hidden_dim": hidden_dim,
                "output_dim": output_dim,
                "num_layers": num_layers,
                "num_heads": num_heads
            }
        }

    def _get_graphsage_config(self) -> Dict[str, Any]:
        """GraphSAGE configuration"""
        hidden_dim = 64
        num_layers = 3
        input_dim = 128
        output_dim = 10

        layers = []

        # Input layer
        layers.append({
            "index": 0,
            "name": "sage_layer_0",
            "type": "SAGEConv",
            "params": input_dim * hidden_dim,
            "input_shape": ["num_nodes", input_dim],
            "output_shape": ["num_nodes", hidden_dim],
            "details": {
                "in_channels": input_dim,
                "out_channels": hidden_dim,
                "aggregation": "mean"
            }
        })

        # Hidden layers
        for i in range(1, num_layers - 1):
            layers.append({
                "index": i,
                "name": f"sage_layer_{i}",
                "type": "SAGEConv",
                "params": hidden_dim * hidden_dim,
                "input_shape": ["num_nodes", hidden_dim],
                "output_shape": ["num_nodes", hidden_dim],
                "details": {
                    "in_channels": hidden_dim,
                    "out_channels": hidden_dim,
                    "aggregation": "mean"
                }
            })

        # Output layer
        layers.append({
            "index": num_layers - 1,
            "name": f"sage_layer_{num_layers - 1}",
            "type": "SAGEConv",
            "params": hidden_dim * output_dim,
            "input_shape": ["num_nodes", hidden_dim],
            "output_shape": ["num_nodes", output_dim],
            "details": {
                "in_channels": hidden_dim,
                "out_channels": output_dim,
                "aggregation": "mean"
            }
        })

        total_params = input_dim * hidden_dim + (num_layers - 2) * hidden_dim * hidden_dim + hidden_dim * output_dim

        return {
            "name": "graphsage",
            "type": "gnn",
            "total_params": total_params,
            "total_params_readable": self._format_params(total_params),
            "layers": layers,
            "architecture": "gnn",
            "config": {
                "input_dim": input_dim,
                "hidden_dim": hidden_dim,
                "output_dim": output_dim,
                "num_layers": num_layers
            }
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
