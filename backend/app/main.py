import uvicorn
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routers import diagnostic, history
from app.config import HOST, PORT, DEBUG

app = FastAPI(
    title="DentAI – AI Dental Diagnostic Assistant API",
    description="Backend service for DentAI, processing X-rays, running YOLOv8 diagnosis, scoring health metrics, and generating reports.",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
)

# Configure CORS so our React frontend (running on e.g., localhost:5173) can query this API
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, specify the exact frontend domain
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include Modular Routers
app.include_router(diagnostic.router)
app.include_router(history.router)

@app.get("/")
async def root():
    """Root endpoint verifying API is alive and providing docs reference."""
    return {
        "app": "DentAI API",
        "status": "online",
        "documentation": "/docs"
    }

@app.get("/api/health")
async def health_check():
    """Simple health check endpoint for deployment validation."""
    return {
        "status": "healthy",
        "version": "1.0.0"
    }

if __name__ == "__main__":
    uvicorn.run(
        "app.main:app",
        host=HOST,
        port=PORT,
        reload=DEBUG
    )
