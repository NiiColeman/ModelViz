import React from 'react';
import {
  Paper,
  Grid,
  Typography,
  Box,
  Chip
} from '@mui/material';
import LayersIcon from '@mui/icons-material/Layers';
import MemoryIcon from '@mui/icons-material/Memory';
import CategoryIcon from '@mui/icons-material/Category';

function ModelStats({ modelData }) {
  const getArchitectureColor = (type) => {
    switch (type) {
      case 'transformer':
        return 'primary';
      case 'resnet':
        return 'secondary';
      case 'convnet':
        return 'success';
      case 'gnn':
        return 'warning';
      default:
        return 'default';
    }
  };

  return (
    <Paper sx={{ p: 3, bgcolor: 'background.paper' }}>
      <Grid container spacing={3}>
        <Grid item xs={12} sm={4}>
          <Box sx={{ display: 'flex', alignItems: 'center', gap: 2 }}>
            <CategoryIcon sx={{ fontSize: 40, color: 'primary.main' }} />
            <Box>
              <Typography variant="body2" color="text.secondary">
                Model Name
              </Typography>
              <Typography variant="h6">
                {modelData.name}
              </Typography>
              <Chip
                label={modelData.architecture}
                color={getArchitectureColor(modelData.type)}
                size="small"
                sx={{ mt: 1 }}
              />
            </Box>
          </Box>
        </Grid>

        <Grid item xs={12} sm={4}>
          <Box sx={{ display: 'flex', alignItems: 'center', gap: 2 }}>
            <MemoryIcon sx={{ fontSize: 40, color: 'secondary.main' }} />
            <Box>
              <Typography variant="body2" color="text.secondary">
                Total Parameters
              </Typography>
              <Typography variant="h6">
                {modelData.total_params_readable}
              </Typography>
              <Typography variant="caption" color="text.secondary">
                {modelData.total_params.toLocaleString()} params
              </Typography>
            </Box>
          </Box>
        </Grid>

        <Grid item xs={12} sm={4}>
          <Box sx={{ display: 'flex', alignItems: 'center', gap: 2 }}>
            <LayersIcon sx={{ fontSize: 40, color: 'success.main' }} />
            <Box>
              <Typography variant="body2" color="text.secondary">
                Total Layers
              </Typography>
              <Typography variant="h6">
                {modelData.layers.length}
              </Typography>
              <Typography variant="caption" color="text.secondary">
                layers
              </Typography>
            </Box>
          </Box>
        </Grid>
      </Grid>
    </Paper>
  );
}

export default ModelStats;
