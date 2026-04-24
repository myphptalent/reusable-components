"""
reCAPTCHA Routes
Endpoints for verifying Google reCAPTCHA tokens
"""

from fastapi import APIRouter, HTTPException, status, Request
from app.models import (
    ReCaptchaRequest,
    ReCaptchaResponse,
)
from app.components import recaptcha

router = APIRouter(prefix="/recaptcha", tags=["reCAPTCHA"])


@router.post("/verify", response_model=ReCaptchaResponse)
async def verify_recaptcha(request: ReCaptchaRequest, http_request: Request) -> ReCaptchaResponse:
    """
    Verify a reCAPTCHA token with Google servers
    
    Args:
        request: ReCaptchaRequest with token
        http_request: FastAPI Request object to get client IP
        
    Returns:
        ReCaptchaResponse with validation result
    """
    if not recaptcha.is_configured():
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="reCAPTCHA is not configured",
        )
    
    try:
        # Get client IP
        client_ip = http_request.client.host if http_request.client else None
        
        is_valid, score = await recaptcha.verify(request.token, client_ip)
        
        if is_valid:
            return ReCaptchaResponse(
                status="success",
                message="reCAPTCHA verified successfully",
                is_valid=True,
                score=score,
            )
        else:
            return ReCaptchaResponse(
                status="failed",
                message="reCAPTCHA verification failed",
                is_valid=False,
                score=score,
            )
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error verifying reCAPTCHA: {str(e)}",
        )
