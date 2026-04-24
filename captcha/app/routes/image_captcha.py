"""
Image CAPTCHA Routes
Endpoints for generating and verifying image-based CAPTCHAs
"""

from fastapi import APIRouter, HTTPException, status
from app.models import (
    ImageCaptchaRequest,
    ImageCaptchaResponse,
    ImageCaptchaVerifyRequest,
    ImageCaptchaVerifyResponse,
)
from app.components import image_captcha

router = APIRouter(prefix="/image", tags=["Image CAPTCHA"])


@router.post("/generate", response_model=ImageCaptchaResponse)
async def generate_image_captcha(request: ImageCaptchaRequest) -> ImageCaptchaResponse:
    """
    Generate a new Image CAPTCHA
    
    Args:
        request: ImageCaptchaRequest with optional size and dimensions
        
    Returns:
        ImageCaptchaResponse with captcha_id and base64 encoded image
    """
    try:
        captcha_id, image_base64 = image_captcha.generate(
            size=request.size,
            width=request.width,
            height=request.height,
        )
        return ImageCaptchaResponse(
            captcha_id=captcha_id,
            image_base64=image_base64,
        )
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error generating CAPTCHA: {str(e)}",
        )


@router.post("/verify", response_model=ImageCaptchaVerifyResponse)
async def verify_image_captcha(request: ImageCaptchaVerifyRequest) -> ImageCaptchaVerifyResponse:
    """
    Verify an Image CAPTCHA answer
    
    Args:
        request: ImageCaptchaVerifyRequest with captcha_id and answer
        
    Returns:
        ImageCaptchaVerifyResponse with validation result
    """
    try:
        is_valid = image_captcha.verify(request.captcha_id, request.answer)
        
        if is_valid:
            return ImageCaptchaVerifyResponse(
                status="success",
                message="CAPTCHA verified successfully",
                is_valid=True,
            )
        else:
            return ImageCaptchaVerifyResponse(
                status="failed",
                message="Invalid CAPTCHA answer or expired",
                is_valid=False,
            )
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error verifying CAPTCHA: {str(e)}",
        )
