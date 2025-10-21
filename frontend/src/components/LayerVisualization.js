import React, { useEffect, useRef } from 'react';
import * as d3 from 'd3';
import { Box } from '@mui/material';

function LayerVisualization({ modelData, selectedLayer, onLayerClick }) {
  const svgRef = useRef(null);

  useEffect(() => {
    if (!modelData || !svgRef.current) return;

    // Clear previous visualization
    d3.select(svgRef.current).selectAll('*').remove();

    const svg = d3.select(svgRef.current);
    const containerWidth = svgRef.current.clientWidth;
    const containerHeight = Math.max(600, modelData.layers.length * 80);

    svg.attr('width', containerWidth)
       .attr('height', containerHeight);

    // Create visualization based on model type
    if (modelData.type === 'gnn') {
      renderGraphVisualization(svg, modelData, containerWidth, containerHeight);
    } else {
      renderSequentialVisualization(svg, modelData, containerWidth, containerHeight);
    }
  }, [modelData, selectedLayer]);

  const renderSequentialVisualization = (svg, modelData, width, height) => {
    const layers = modelData.layers;
    const margin = { top: 50, right: 50, bottom: 50, left: 150 };
    const layerHeight = 60;
    const layerWidth = width - margin.left - margin.right - 200;
    const spacing = Math.min(80, (height - margin.top - margin.bottom) / layers.length);

    // Create main group
    const g = svg.append('g')
      .attr('transform', `translate(${margin.left}, ${margin.top})`);

    // Draw connections first (so they appear behind)
    for (let i = 0; i < layers.length - 1; i++) {
      g.append('line')
        .attr('class', 'connection-line')
        .attr('x1', layerWidth / 2)
        .attr('y1', i * spacing + layerHeight / 2)
        .attr('x2', layerWidth / 2)
        .attr('y2', (i + 1) * spacing - layerHeight / 2)
        .attr('stroke', '#4a5568')
        .attr('stroke-width', 2)
        .attr('opacity', 0.3);
    }

    // Draw layers
    const layerGroups = g.selectAll('.layer')
      .data(layers)
      .enter()
      .append('g')
      .attr('class', 'layer-node')
      .attr('transform', (d, i) => `translate(0, ${i * spacing})`)
      .style('cursor', 'pointer')
      .on('click', function(event, d) {
        onLayerClick(d);
      });

    // Layer rectangles
    layerGroups.append('rect')
      .attr('width', layerWidth)
      .attr('height', layerHeight)
      .attr('rx', 8)
      .attr('fill', d => {
        if (selectedLayer && d.index === selectedLayer.index) {
          return '#667eea';
        }
        return getLayerColor(d.type);
      })
      .attr('stroke', d => {
        if (selectedLayer && d.index === selectedLayer.index) {
          return '#fff';
        }
        return 'none';
      })
      .attr('stroke-width', 3)
      .style('transition', 'all 0.3s ease')
      .on('mouseover', function() {
        d3.select(this)
          .attr('opacity', 0.8)
          .attr('transform', 'scale(1.02)');
      })
      .on('mouseout', function() {
        d3.select(this)
          .attr('opacity', 1)
          .attr('transform', 'scale(1)');
      });

    // Layer labels
    layerGroups.append('text')
      .attr('x', 15)
      .attr('y', layerHeight / 2 - 5)
      .attr('fill', '#fff')
      .attr('font-size', '14px')
      .attr('font-weight', 'bold')
      .text(d => d.name || `Layer ${d.index}`);

    // Layer type
    layerGroups.append('text')
      .attr('x', 15)
      .attr('y', layerHeight / 2 + 15)
      .attr('fill', '#e2e8f0')
      .attr('font-size', '12px')
      .text(d => d.type);

    // Parameters count (right side)
    layerGroups.append('text')
      .attr('x', layerWidth - 15)
      .attr('y', layerHeight / 2 + 5)
      .attr('fill', '#fff')
      .attr('font-size', '12px')
      .attr('text-anchor', 'end')
      .text(d => {
        if (!d.params) return '';
        if (d.params >= 1e6) return `${(d.params / 1e6).toFixed(2)}M`;
        if (d.params >= 1e3) return `${(d.params / 1e3).toFixed(2)}K`;
        return d.params;
      });

    // Shape information
    layerGroups.append('text')
      .attr('x', layerWidth + 10)
      .attr('y', layerHeight / 2 + 5)
      .attr('fill', '#a0aec0')
      .attr('font-size', '11px')
      .text(d => {
        if (!d.output_shape) return '';
        const shape = d.output_shape.map(s => typeof s === 'string' ? s : s).join('×');
        return shape;
      });
  };

  const renderGraphVisualization = (svg, modelData, width, height) => {
    // For GNN, render as a network graph
    const layers = modelData.layers;
    const centerX = width / 2;
    const centerY = height / 2;
    const radius = Math.min(width, height) / 3;

    const g = svg.append('g');

    // Position layers in a circular layout
    layers.forEach((layer, i) => {
      const angle = (i / layers.length) * 2 * Math.PI - Math.PI / 2;
      layer.x = centerX + radius * Math.cos(angle);
      layer.y = centerY + radius * Math.sin(angle);
    });

    // Draw connections
    for (let i = 0; i < layers.length - 1; i++) {
      g.append('line')
        .attr('x1', layers[i].x)
        .attr('y1', layers[i].y)
        .attr('x2', layers[i + 1].x)
        .attr('y2', layers[i + 1].y)
        .attr('stroke', '#4a5568')
        .attr('stroke-width', 2)
        .attr('opacity', 0.3);
    }

    // Draw layer nodes
    const nodes = g.selectAll('.layer-node')
      .data(layers)
      .enter()
      .append('g')
      .attr('class', 'layer-node')
      .attr('transform', d => `translate(${d.x}, ${d.y})`)
      .style('cursor', 'pointer')
      .on('click', function(event, d) {
        onLayerClick(d);
      });

    nodes.append('circle')
      .attr('r', 40)
      .attr('fill', d => {
        if (selectedLayer && d.index === selectedLayer.index) {
          return '#667eea';
        }
        return getLayerColor(d.type);
      })
      .attr('stroke', d => {
        if (selectedLayer && d.index === selectedLayer.index) {
          return '#fff';
        }
        return 'none';
      })
      .attr('stroke-width', 3);

    nodes.append('text')
      .attr('text-anchor', 'middle')
      .attr('dy', -5)
      .attr('fill', '#fff')
      .attr('font-size', '12px')
      .attr('font-weight', 'bold')
      .text(d => d.type);

    nodes.append('text')
      .attr('text-anchor', 'middle')
      .attr('dy', 10)
      .attr('fill', '#e2e8f0')
      .attr('font-size', '10px')
      .text(d => d.index);
  };

  const getLayerColor = (type) => {
    const colors = {
      'Conv2d': '#4299e1',
      'Linear': '#48bb78',
      'MultiHeadAttention': '#ed8936',
      'Embedding': '#9f7aea',
      'LayerNorm': '#38b2ac',
      'BatchNorm2d': '#38b2ac',
      'MaxPool2d': '#f56565',
      'AvgPool2d': '#f56565',
      'ReLU': '#ecc94b',
      'Dropout': '#fc8181',
      'GCNConv': '#667eea',
      'GATConv': '#764ba2',
      'SAGEConv': '#f093fb',
      'default': '#718096'
    };
    return colors[type] || colors['default'];
  };

  return (
    <Box sx={{ width: '100%', height: '100%', overflow: 'auto' }}>
      <svg ref={svgRef} style={{ width: '100%', minHeight: '600px' }}></svg>
    </Box>
  );
}

export default LayerVisualization;
