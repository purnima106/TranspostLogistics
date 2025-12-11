"""
Main FastAPI application entry point.
Sets up the API with routers, CORS, and middleware.
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.controllers.delay_controller import router as delay_router

# Create FastAPI application instance
app = FastAPI(
    title="Logistics AI Application",
    description="AI-powered logistics application for route optimization and delay prediction",
    version="1.0.0"
)

# Configure CORS (Cross-Origin Resource Sharing)
# This allows the React frontend to make requests to this backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",  # Vite default port
        "http://localhost:3000",  # Alternative React port
        "http://127.0.0.1:5173",
        "http://127.0.0.1:3000",
    ],
    allow_credentials=True,
    allow_methods=["*"],  # Allow all HTTP methods (GET, POST, etc.)
    allow_headers=["*"],  # Allow all headers
)

# Include routers
# This registers the delay prediction endpoints
app.include_router(delay_router)


@app.get("/")
async def root():
    """
    Root endpoint - API welcome message.
    
    Returns:
        Dictionary with API information
    """
    return {
        "message": "Welcome to Transpost Logistics AI Application API",
        "version": "1.0.0",
        "docs": "/docs",
        "endpoints": {
            "predict": "/api/predict",
            "health": "/api/health"
        }
    }


@app.get("/health")
async def health():
    """
    Application-level health check endpoint.
    
    Returns:
        Dictionary with health status
    """
    return {"status": "healthy", "service": "logistics-api"}

