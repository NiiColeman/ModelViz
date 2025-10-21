"""
Example script to test model parsing with different architectures
"""
import sys
sys.path.append('../backend')

from app.parsers.transformer_parser import TransformerParser
from app.parsers.cnn_parser import CNNParser
from app.parsers.gnn_parser import GNNParser
import json

def test_transformer():
    print("Testing Transformer Parser...")
    parser = TransformerParser()

    # Test BERT
    bert_info = parser.get_builtin_model("bert-base")
    print(f"\nBERT Model: {bert_info['name']}")
    print(f"Total Parameters: {bert_info['total_params_readable']}")
    print(f"Number of Layers: {len(bert_info['layers'])}")

    # Test GPT-2
    gpt_info = parser.get_builtin_model("gpt2")
    print(f"\nGPT-2 Model: {gpt_info['name']}")
    print(f"Total Parameters: {gpt_info['total_params_readable']}")
    print(f"Number of Layers: {len(gpt_info['layers'])}")

def test_cnn():
    print("\n\nTesting CNN Parser...")
    parser = CNNParser()

    # Test ResNet50
    resnet_info = parser.get_builtin_model("resnet50")
    print(f"\nResNet50 Model: {resnet_info['name']}")
    print(f"Total Parameters: {resnet_info['total_params_readable']}")
    print(f"Number of Layers: {len(resnet_info['layers'])}")

    # Test VGG16
    vgg_info = parser.get_builtin_model("vgg16")
    print(f"\nVGG16 Model: {vgg_info['name']}")
    print(f"Total Parameters: {vgg_info['total_params_readable']}")
    print(f"Number of Layers: {len(vgg_info['layers'])}")

def test_gnn():
    print("\n\nTesting GNN Parser...")
    parser = GNNParser()

    # Test GCN
    gcn_info = parser.get_builtin_model("gcn")
    print(f"\nGCN Model: {gcn_info['name']}")
    print(f"Total Parameters: {gcn_info['total_params_readable']}")
    print(f"Number of Layers: {len(gcn_info['layers'])}")

    # Test GAT
    gat_info = parser.get_builtin_model("gat")
    print(f"\nGAT Model: {gat_info['name']}")
    print(f"Total Parameters: {gat_info['total_params_readable']}")
    print(f"Number of Layers: {len(gat_info['layers'])}")

if __name__ == "__main__":
    print("="*60)
    print("ModelViz - Testing Model Parsers")
    print("="*60)

    test_transformer()
    test_cnn()
    test_gnn()

    print("\n" + "="*60)
    print("All tests completed!")
    print("="*60)
