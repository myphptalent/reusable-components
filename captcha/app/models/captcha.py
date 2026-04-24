from pydantic import BaseModel, Field
from enum import Enum
from typing import Optional, Any


class CaptchaType(str, Enum):
    """Supported CAPTCHA types"""
    MATH = "math"
    IMAGE = "image"
    RECAPTCHA = "recaptcha"


class CaptchaRequest(BaseModel):
    """Base CAPTCHA request model"""
    captcha_type: CaptchaType


class CaptchaResponse(BaseModel):
    """Base CAPTCHA response model"""
    status: str
    message: str
    data: Optional[Any] = None


class MathCaptchaRequest(BaseModel):
    """Math CAPTCHA request model"""
    difficulty: str = Field(default="medium", description="Difficulty level: easy, medium, hard")


class MathCaptchaResponse(BaseModel):
    """Math CAPTCHA response model"""
    captcha_id: str
    question: str
    status: str = "success"
    message: str = "Math CAPTCHA generated successfully"


class MathCaptchaVerifyRequest(BaseModel):
    """Math CAPTCHA verification request"""
    captcha_id: str
    answer: int


class MathCaptchaVerifyResponse(BaseModel):
    """Math CAPTCHA verification response"""
    status: str
    message: str
    is_valid: bool


class ImageCaptchaRequest(BaseModel):
    """Image CAPTCHA request model"""
    size: int = Field(default=5, description="Number of characters in CAPTCHA")
    width: int = Field(default=250, description="Width of CAPTCHA image")
    height: int = Field(default=100, description="Height of CAPTCHA image")


class ImageCaptchaResponse(BaseModel):
    """Image CAPTCHA response model"""
    captcha_id: str
    image_base64: str
    status: str = "success"
    message: str = "Image CAPTCHA generated successfully"


class ImageCaptchaVerifyRequest(BaseModel):
    """Image CAPTCHA verification request"""
    captcha_id: str
    answer: str


class ImageCaptchaVerifyResponse(BaseModel):
    """Image CAPTCHA verification response"""
    status: str
    message: str
    is_valid: bool


class ReCaptchaRequest(BaseModel):
    """reCAPTCHA request model"""
    token: str = Field(description="reCAPTCHA token from frontend")


class ReCaptchaResponse(BaseModel):
    """reCAPTCHA response model"""
    status: str
    message: str
    is_valid: bool
    score: Optional[float] = None


class HealthResponse(BaseModel):
    """Health check response model"""
    status: str
    service: str
    version: str
    message: str
