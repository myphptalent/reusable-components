"""
Health Check Routes
Simple endpoint to verify service health
"""

from fastapi import APIRouter
from app.models import HealthResponse
from app.config import settings

router = APIRouter(tags=["Health"])


@router.get("/health", response_model=HealthResponse)
async def health_check() -> HealthResponse:
    """
    Health check endpoint
    
    Returns:
        HealthResponse with service status
    """
    return HealthResponse(
        status="healthy",
        service="captcha-service",
        version=settings.api_version,
        message="CAPTCHA service is running",
    )
