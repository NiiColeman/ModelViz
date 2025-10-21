import React, { useState, useEffect } from 'react';
import {
  Container,
  AppBar,
  Toolbar,
  Typography,
  Box,
  Paper,
  Grid,
  Button,
  Select,
  MenuItem,
  FormControl,
  InputLabel,
  Card,
  CardContent,
  Chip,
  Divider
} from '@mui/material';
import { ThemeProvider, createTheme } from '@mui/material/styles';
import ModelSelector from './components/ModelSelector';
import LayerVisualization from './components/LayerVisualization';
import LayerDetails from './components/LayerDetails';
import ModelStats from './components/ModelStats';
import axios from 'axios';
import './App.css';

// API base URL - uses environment variable in production, falls back to proxy in development
const API_URL = process.env.REACT_APP_API_URL || '';

const darkTheme = createTheme({
  palette: {
    mode: 'dark',
    primary: {
      main: '#667eea',
    },
    secondary: {
      main: '#764ba2',
    },
    background: {
      default: '#1a1a2e',
      paper: '#16213e',
    },
  },
});

function App() {
  const [modelData, setModelData] = useState(null);
  const [selectedLayer, setSelectedLayer] = useState(null);
  const [loading, setLoading] = useState(false);
  const [availableModels, setAvailableModels] = useState(null);

  useEffect(() => {
    // Fetch available models on mount
    axios.get(`${API_URL}/models/list`)
      .then(response => {
        setAvailableModels(response.data);
      })
      .catch(error => {
        console.error('Error fetching models:', error);
      });
  }, []);

  const handleModelSelect = async (modelType, modelName) => {
    setLoading(true);
    try {
      const response = await axios.get(`${API_URL}/models/builtin/${modelType}?model_name=${modelName}`);
      setModelData(response.data);
      setSelectedLayer(null);
    } catch (error) {
      console.error('Error loading model:', error);
    } finally {
      setLoading(false);
    }
  };

  const handleLayerClick = (layer) => {
    setSelectedLayer(layer);
  };

  return (
    <ThemeProvider theme={darkTheme}>
      <Box sx={{ flexGrow: 1, minHeight: '100vh', bgcolor: 'background.default' }}>
        <AppBar position="static" elevation={0}>
          <Toolbar>
            <Typography variant="h5" component="div" sx={{ flexGrow: 1, fontWeight: 'bold' }}>
              🧠 ModelViz
            </Typography>
            <Typography variant="subtitle1" sx={{ opacity: 0.8 }}>
              Deep Learning Model Visualizer
            </Typography>
          </Toolbar>
        </AppBar>

        <Container maxWidth="xl" sx={{ mt: 4, mb: 4 }}>
          <Grid container spacing={3}>
            {/* Model Selector */}
            <Grid item xs={12}>
              <Paper sx={{ p: 3, bgcolor: 'background.paper' }}>
                <ModelSelector
                  availableModels={availableModels}
                  onModelSelect={handleModelSelect}
                  loading={loading}
                />
              </Paper>
            </Grid>

            {/* Model Stats */}
            {modelData && (
              <Grid item xs={12}>
                <ModelStats modelData={modelData} />
              </Grid>
            )}

            {/* Main Visualization Area */}
            {modelData && (
              <Grid item xs={12} lg={8}>
                <Paper sx={{ p: 3, bgcolor: 'background.paper', minHeight: '600px' }}>
                  <Typography variant="h6" gutterBottom>
                    Model Architecture
                  </Typography>
                  <LayerVisualization
                    modelData={modelData}
                    selectedLayer={selectedLayer}
                    onLayerClick={handleLayerClick}
                  />
                </Paper>
              </Grid>
            )}

            {/* Layer Details Panel */}
            {modelData && (
              <Grid item xs={12} lg={4}>
                <Paper sx={{ p: 3, bgcolor: 'background.paper', minHeight: '600px' }}>
                  <Typography variant="h6" gutterBottom>
                    Layer Details
                  </Typography>
                  <LayerDetails
                    layer={selectedLayer}
                    modelType={modelData.type}
                  />
                </Paper>
              </Grid>
            )}

            {/* Instructions */}
            {!modelData && (
              <Grid item xs={12}>
                <Card sx={{ bgcolor: 'background.paper' }}>
                  <CardContent>
                    <Typography variant="h6" gutterBottom>
                      Welcome to ModelViz!
                    </Typography>
                    <Typography variant="body1" paragraph>
                      Select a model type and architecture above to start visualizing.
                    </Typography>
                    <Typography variant="body2" color="text.secondary">
                      Supported architectures:
                    </Typography>
                    <Box sx={{ mt: 2, display: 'flex', gap: 1, flexWrap: 'wrap' }}>
                      <Chip label="Transformers" color="primary" />
                      <Chip label="ResNets" color="secondary" />
                      <Chip label="ConvNets" color="primary" />
                      <Chip label="GNNs" color="secondary" />
                    </Box>
                  </CardContent>
                </Card>
              </Grid>
            )}
          </Grid>
        </Container>
      </Box>
    </ThemeProvider>
  );
}

export default App;
