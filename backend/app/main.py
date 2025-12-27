from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.chat import router as chat_router
from app.api.translation import router as translation_router
from app.api.content_enhancements import router as content_enhancements_router

app = FastAPI(
    title="Physical AI & Humanoid Robotics Book API",
    description="Backend API for the Physical AI & Humanoid Robotics book with RAG chatbot functionality",
    version="0.1.0",
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, replace with specific origins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include API routers
app.include_router(chat_router, prefix="/api/v1", tags=["chat"])
app.include_router(translation_router, prefix="/api/v1", tags=["translation"])
app.include_router(content_enhancements_router, prefix="/api/v1", tags=["content_enhancements"])

@app.get("/")
def read_root():
    return {"message": "Physical AI & Humanoid Robotics Book API"}

@app.get("/health")
def health_check():
    return {"status": "healthy"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)