"""
Math CAPTCHA Routes
Endpoints for generating and verifying math CAPTCHAs
"""

from fastapi import APIRouter, HTTPException, status
from app.models import (
    MathCaptchaRequest,
    MathCaptchaResponse,
    MathCaptchaVerifyRequest,
    MathCaptchaVerifyResponse,
)
from app.components import math_captcha

router = APIRouter(prefix="/math", tags=["Math CAPTCHA"])


@router.post("/generate", response_model=MathCaptchaResponse)
async def generate_math_captcha(request: MathCaptchaRequest) -> MathCaptchaResponse:
    """
    Generate a new Math CAPTCHA challenge
    
    Args:
        request: MathCaptchaRequest with difficulty level
        
    Returns:
        MathCaptchaResponse with captcha_id and question
    """
    try:
        captcha_id, question = math_captcha.generate(difficulty=request.difficulty)
        return MathCaptchaResponse(
            captcha_id=captcha_id,
            question=question,
        )
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error generating CAPTCHA: {str(e)}",
        )


@router.post("/verify", response_model=MathCaptchaVerifyResponse)
async def verify_math_captcha(request: MathCaptchaVerifyRequest) -> MathCaptchaVerifyResponse:
    """
    Verify a Math CAPTCHA answer
    
    Args:
        request: MathCaptchaVerifyRequest with captcha_id and answer
        
    Returns:
        MathCaptchaVerifyResponse with validation result
    """
    try:
        is_valid = math_captcha.verify(request.captcha_id, request.answer)
        
        if is_valid:
            return MathCaptchaVerifyResponse(
                status="success",
                message="CAPTCHA verified successfully",
                is_valid=True,
            )
        else:
            return MathCaptchaVerifyResponse(
                status="failed",
                message="Invalid CAPTCHA answer or expired",
                is_valid=False,
            )
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error verifying CAPTCHA: {str(e)}",
        )
