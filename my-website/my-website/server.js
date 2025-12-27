// server.js - Development server with API proxy
const express = require('express');
const path = require('path');
const { createProxyMiddleware } = require('http-proxy-middleware');

const app = express();

// Serve static files from the Docusaurus build directory
app.use(express.static(path.join(__dirname, 'build')));

// Proxy API requests to the backend
app.use('/api', createProxyMiddleware({
  target: 'http://localhost:8000',
  changeOrigin: true,
  pathRewrite: {
    '^/api': '/api/v1', // Rewrite /api to /api/v1 to match backend API structure
  },
  onProxyReq: (proxyReq, req, res) => {
    console.log(`Proxying ${req.method} ${req.url} to http://localhost:8000/api/v1`);
  },
  onProxyRes: (proxyRes, req, res) => {
    console.log(`Response from backend: ${proxyRes.statusCode} for ${req.url}`);
  }
}));

// Fallback to index.html for client-side routing
app.get('*', (req, res) => {
  res.sendFile(path.join(__dirname, 'build', 'index.html'));
});

const PORT = process.env.PORT || 3000;
app.listen(PORT, () => {
  console.log(`Development server running on port ${PORT}`);
  console.log(`Proxying API requests from /api to http://localhost:8000/api/v1`);
});