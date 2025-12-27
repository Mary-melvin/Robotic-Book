# Quickstart Guide: Physical AI & Humanoid Robotics Book

## Prerequisites

- Node.js (LTS version)
- Python 3.11+
- npm or yarn
- Git

## Setup Instructions

### 1. Clone the Repository
```bash
git clone <repository-url>
cd <repository-name>
```

### 2. Set up the Frontend (Docusaurus)

```bash
# Navigate to the website directory
cd my-website

# Install dependencies
npm install

# Start the development server
npm start
```

The website will be available at `http://localhost:3000`.

### 3. Set up the Backend (FastAPI)

```bash
# Navigate to the backend directory
cd backend

# Create a virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Start the development server
uvicorn app.main:app --reload --port 8000
```

The backend API will be available at `http://localhost:8000`.

### 4. Environment Configuration

Create a `.env` file in the backend directory with the following variables:

```env
QDRANT_URL=https://fe178475-19b7-4999-b0c4-9700731990c2.europe-west3-0.gcp.cloud.qdrant.io
QDRANT_API_KEY=eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJhY2Nlc3MiOiJtIn0.ed3DvqYNXo99w8V2aAz22zIlklHq2-ocuC-ECAw2Llk
NEON_DATABASE_URL=postgresql://neondb_owner:npg_Bx1WhFmNUO8X@ep-square-night-adpdtuu7-pooler.c-2.us-east-1.aws.neon.tech/neondb?sslmode=require&channel_binding=require
TRANSLATION_API_KEY=your_translation_api_key
SECRET_KEY=your_secret_key
```

## Project Structure

```
my-website/                 # Docusaurus frontend
├── docs/                   # Book content
│   ├── intro-to-physical-ai/
│   ├── basics-humanoid-robotics/
│   ├── ros2-fundamentals/
│   ├── digital-twin-simulation/
│   ├── vision-language-action/
│   └── capstone-ai-robot/
├── src/                    # Custom React components
├── static/                 # Static assets
├── docusaurus.config.js    # Docusaurus configuration
└── package.json            # Dependencies and scripts

backend/                    # FastAPI backend
├── app/
│   ├── main.py            # Application entry point
│   ├── models/            # Data models
│   ├── services/          # Business logic
│   ├── api/               # API endpoints
│   └── utils/             # Utility functions
├── requirements.txt       # Python dependencies
└── pyproject.toml         # Project configuration
```

## Adding New Content

To add a new chapter:

1. Create a new directory in `my-website/docs/` with your chapter name
2. Add an `index.md` file with the required structure:
   ```markdown
   ---
   id: chapter-title
   title: Chapter Title
   sidebar_label: Chapter Title
   ---

   ## Learning Objectives
   - Objective 1
   - Objective 2

   ## Introduction
   Introduction content here...

   ## Key Concepts
   Key concepts explained here...

   ## Practical Example
   Practical example content here...

   ## Summary
   Summary of the chapter...

   ## Further Reading
   - Resource 1
   - Resource 2
   ```

## API Endpoints

### RAG Chatbot
- `POST /chat/query` - Submit a query to the RAG chatbot

### Translation
- `POST /translate` - Translate content to Urdu

## Development Commands

### Frontend Commands
```bash
npm start                    # Start development server
npm run build               # Build for production
npm run serve               # Serve built files locally
npm run docusaurus clear    # Clear cache
```

### Backend Commands
```bash
# Run with uvicorn
uvicorn app.main:app --reload

# Run tests
pytest

# Format code
black app/
```

## Deployment

### Frontend (GitHub Pages)
```bash
# Build the site
npm run build

# Deploy to GitHub Pages
npm run deploy
```

### Backend
Deploy the FastAPI application to a platform like Railway, Heroku, or any cloud provider that supports Python applications.

## Troubleshooting

### Common Issues

1. **Port already in use**
   - Change the port in the start commands or stop the conflicting process

2. **Dependency conflicts**
   - Clear node_modules and reinstall: `rm -rf node_modules && npm install`
   - Or recreate Python venv: `rm -rf venv && python -m venv venv`

3. **Environment variables not loaded**
   - Ensure `.env` file is in the correct location
   - Restart the development server after adding environment variables