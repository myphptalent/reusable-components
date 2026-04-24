"""
FastAPI CAPTCHA Service Application
Main entry point for the CAPTCHA service
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.config import settings
from app.routes import (
    health_router,
    math_router,
    image_router,
    recaptcha_router,
)


def create_app() -> FastAPI:
    """
    Create and configure FastAPI application
    
    Returns:
        Configured FastAPI application instance
    """
    app = FastAPI(
        title=settings.api_title,
        description=settings.api_description,
        version=settings.api_version,
        debug=settings.debug,
    )
    
    # Add CORS middleware
    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )
    
    # Include routers
    app.include_router(health_router)
    app.include_router(math_router, prefix="/api/captcha")
    app.include_router(image_router, prefix="/api/captcha")
    app.include_router(recaptcha_router, prefix="/api/captcha")
    
    @app.get("/")
    async def root():
        """Root endpoint"""
        return {
            "message": "Welcome to CAPTCHA Service API",
            "version": settings.api_version,
            "docs": "/docs",
            "openapi_schema": "/openapi.json",
        }
    
    return app


# Create application instance
app = create_app()
