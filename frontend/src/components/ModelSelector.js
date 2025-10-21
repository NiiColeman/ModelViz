import React, { useState } from 'react';
import {
  Box,
  FormControl,
  InputLabel,
  Select,
  MenuItem,
  Button,
  Grid,
  CircularProgress
} from '@mui/material';
import VisibilityIcon from '@mui/icons-material/Visibility';

function ModelSelector({ availableModels, onModelSelect, loading }) {
  const [modelType, setModelType] = useState('');
  const [modelName, setModelName] = useState('');

  const handleModelTypeChange = (event) => {
    setModelType(event.target.value);
    setModelName(''); // Reset model name when type changes
  };

  const handleModelNameChange = (event) => {
    setModelName(event.target.value);
  };

  const handleVisualize = () => {
    if (modelType && modelName) {
      onModelSelect(modelType, modelName);
    }
  };

  const getModelsForType = () => {
    if (!modelType || !availableModels) return [];

    switch (modelType) {
      case 'transformer':
        return availableModels.transformers || [];
      case 'resnet':
        return availableModels.resnets || [];
      case 'convnet':
        return availableModels.convnets || [];
      case 'gnn':
        return availableModels.gnns || [];
      default:
        return [];
    }
  };

  return (
    <Box>
      <Grid container spacing={2} alignItems="center">
        <Grid item xs={12} sm={4}>
          <FormControl fullWidth>
            <InputLabel>Model Type</InputLabel>
            <Select
              value={modelType}
              label="Model Type"
              onChange={handleModelTypeChange}
              disabled={loading}
            >
              <MenuItem value="transformer">Transformer</MenuItem>
              <MenuItem value="resnet">ResNet</MenuItem>
              <MenuItem value="convnet">ConvNet</MenuItem>
              <MenuItem value="gnn">Graph Neural Network</MenuItem>
            </Select>
          </FormControl>
        </Grid>

        <Grid item xs={12} sm={4}>
          <FormControl fullWidth disabled={!modelType || loading}>
            <InputLabel>Model Architecture</InputLabel>
            <Select
              value={modelName}
              label="Model Architecture"
              onChange={handleModelNameChange}
            >
              {getModelsForType().map((model) => (
                <MenuItem key={model} value={model}>
                  {model}
                </MenuItem>
              ))}
            </Select>
          </FormControl>
        </Grid>

        <Grid item xs={12} sm={4}>
          <Button
            variant="contained"
            size="large"
            fullWidth
            onClick={handleVisualize}
            disabled={!modelType || !modelName || loading}
            startIcon={loading ? <CircularProgress size={20} /> : <VisibilityIcon />}
          >
            {loading ? 'Loading...' : 'Visualize'}
          </Button>
        </Grid>
      </Grid>
    </Box>
  );
}

export default ModelSelector;
