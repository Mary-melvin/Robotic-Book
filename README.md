# Physical AI & Humanoid Robotics Book

This project implements a comprehensive textbook on Physical AI and Humanoid Robotics with integrated AI-powered features including a RAG chatbot, content translation, and learning enhancement tools.

## Features

- **6 Structured Chapters**: Introduction to Physical AI, Basics of Humanoid Robotics, ROS 2 Fundamentals, Digital Twin Simulation, Vision-Language-Action Systems, and Capstone: Simple AI-Robot Pipeline
- **RAG Chatbot**: AI assistant that answers questions based only on book content with source citations
- **Content Translation**: One-click translation to Urdu and other languages
- **Auto-generated Content**: Summaries, quizzes, and learning boosters for each chapter
- **Modern UI**: Clean, responsive Docusaurus-based interface

## Architecture

The project follows a microservices architecture with:

- **Frontend**: Docusaurus-based static site for the textbook content
- **Backend**: FastAPI-based API for RAG, translation, and content enhancement services
- **Storage**: Qdrant vector store for RAG functionality and Neon database for structured data

## Setup

### Frontend (Docusaurus)

```bash
cd my-website
npm install
npm start
```

### Backend (FastAPI)

```bash
cd backend
pip install -r requirements.txt
uvicorn app.main:app --reload
```

## API Endpoints

### Chat Service
- `POST /api/v1/chat/query` - Submit a query to the RAG chatbot

### Translation Service
- `POST /api/v1/translate` - Translate content to specified language

### Content Enhancement Service
- `GET /api/v1/summary/{chapter_id}` - Get chapter summary
- `GET /api/v1/quiz/{chapter_id}` - Get chapter quiz
- `GET /api/v1/learning-booster/{chapter_id}` - Get learning booster content

## Development

### Running Tests
```bash
# Backend tests
cd backend
python -m pytest
```

### Building for Production
```bash
# Frontend
cd my-website
npm run build

# Backend (deployment specific)
cd backend
# Deployment instructions would go here
```

## Project Structure

```
my-website/                 # Docusaurus frontend
├── docs/                   # Book content
├── src/                    # Custom React components
├── static/                 # Static assets
└── package.json            # Dependencies

backend/                    # FastAPI backend
├── app/
│   ├── models/             # Pydantic models
│   ├── services/           # Business logic
│   ├── api/                # API endpoints
│   └── utils/              # Utility functions
├── requirements.txt        # Python dependencies
└── pyproject.toml         # Project configuration
```

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

## License

This project is licensed under the MIT License.# note-app
