from .health import router as health_router
from .math_captcha import router as math_router
from .image_captcha import router as image_router
from .recaptcha import router as recaptcha_router

__all__ = [
    "health_router",
    "math_router",
    "image_router",
    "recaptcha_router",
]
