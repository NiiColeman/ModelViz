import React, { useState } from 'react';
import {
  Box,
  Typography,
  Divider,
  Chip,
  TextField,
  Button,
  Alert
} from '@mui/material';
import EditIcon from '@mui/icons-material/Edit';

function LayerDetails({ layer, modelType }) {
  const [editMode, setEditMode] = useState(false);

  if (!layer) {
    return (
      <Box sx={{ textAlign: 'center', py: 4 }}>
        <Typography variant="body1" color="text.secondary">
          Select a layer to view details
        </Typography>
      </Box>
    );
  }

  const renderShapeInfo = (shape) => {
    if (!shape || shape.length === 0) return 'N/A';
    return shape.map(s => typeof s === 'string' ? s : s.toString()).join(' × ');
  };

  const renderDetailItem = (label, value) => (
    <Box sx={{ mb: 2 }}>
      <Typography variant="caption" color="text.secondary" sx={{ display: 'block' }}>
        {label}
      </Typography>
      <Typography variant="body1" sx={{ fontWeight: 500 }}>
        {value}
      </Typography>
    </Box>
  );

  return (
    <Box>
      {/* Layer Header */}
      <Box sx={{ mb: 3 }}>
        <Typography variant="h6" gutterBottom>
          {layer.name || `Layer ${layer.index}`}
        </Typography>
        <Chip
          label={layer.type}
          color="primary"
          size="small"
          sx={{ mr: 1 }}
        />
        <Chip
          label={`${layer.params ? layer.params.toLocaleString() : 0} params`}
          size="small"
          variant="outlined"
        />
      </Box>

      <Divider sx={{ mb: 3 }} />

      {/* Shape Information */}
      <Typography variant="subtitle2" gutterBottom sx={{ fontWeight: 'bold' }}>
        Shape Information
      </Typography>
      {renderDetailItem('Input Shape', renderShapeInfo(layer.input_shape))}
      {renderDetailItem('Output Shape', renderShapeInfo(layer.output_shape))}

      <Divider sx={{ my: 3 }} />

      {/* Layer-specific Details */}
      {layer.details && Object.keys(layer.details).length > 0 && (
        <>
          <Typography variant="subtitle2" gutterBottom sx={{ fontWeight: 'bold' }}>
            Layer Configuration
          </Typography>
          {Object.entries(layer.details).map(([key, value]) => (
            <Box key={key} sx={{ mb: 2 }}>
              <Typography variant="caption" color="text.secondary" sx={{ display: 'block' }}>
                {key.replace(/_/g, ' ').replace(/\b\w/g, l => l.toUpperCase())}
              </Typography>
              <Typography variant="body1" sx={{ fontWeight: 500 }}>
                {Array.isArray(value) ? value.join(' × ') : String(value)}
              </Typography>
            </Box>
          ))}
        </>
      )}

      <Divider sx={{ my: 3 }} />

      {/* Interactive Controls */}
      <Box>
        <Typography variant="subtitle2" gutterBottom sx={{ fontWeight: 'bold' }}>
          Interactive Controls
        </Typography>
        <Alert severity="info" sx={{ mb: 2 }}>
          Click on layer properties above to modify parameters and see real-time updates.
        </Alert>
        <Button
          variant="outlined"
          size="small"
          startIcon={<EditIcon />}
          onClick={() => setEditMode(!editMode)}
        >
          {editMode ? 'Done Editing' : 'Edit Parameters'}
        </Button>

        {editMode && (
          <Box sx={{ mt: 2 }}>
            <Typography variant="caption" color="text.secondary">
              Parameter editing interface coming soon...
            </Typography>
          </Box>
        )}
      </Box>

      {/* Architecture-specific Info */}
      {modelType && (
        <>
          <Divider sx={{ my: 3 }} />
          <Box>
            <Typography variant="caption" color="text.secondary">
              Architecture Type: {modelType.toUpperCase()}
            </Typography>
          </Box>
        </>
      )}
    </Box>
  );
}

export default LayerDetails;
