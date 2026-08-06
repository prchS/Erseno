"""
Erseno - Persistent Personal Intelligence System
Main FastAPI application entry point
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from contextlib import asynccontextmanager

from app.core.config import settings
from app.api.routes import health, auth, chat, memory, search, documents

# Lifespan context manager for startup/shutdown
@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup
    print("🚀 Starting Erseno...")
    yield
    # Shutdown
    print("🛑 Shutting down Erseno...")

# Create FastAPI app
app = FastAPI(
    title="Erseno API",
    description="Persistent Personal Intelligence System",
    version="0.1.0",
    lifespan=lifespan
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# API routes
app.include_router(health.router)
app.include_router(auth.router)
app.include_router(chat.router)
app.include_router(memory.router)
app.include_router(search.router)
app.include_router(documents.router)

# Root endpoint
@app.get("/", tags=["Health"])
async def root():
    """Root endpoint"""
    return {
        "name": "Erseno",
        "description": "Persistent Personal Intelligence System",
        "version": "0.1.0",
        "docs": "/docs",
        "status": "running"
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "app.main:app",
        host="0.0.0.0",
        port=8000,
        reload=settings.DEBUG
    )
