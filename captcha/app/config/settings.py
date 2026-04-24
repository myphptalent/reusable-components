from pydantic_settings import BaseSettings
from typing import Optional


class Settings(BaseSettings):
    """
    Application Settings
    Load configuration from environment variables and .env file
    """
    
    # API Configuration
    api_title: str = "CAPTCHA Service API"
    api_version: str = "1.0.0"
    api_description: str = "Reusable CAPTCHA/reCAPTCHA component for FastAPI"
    api_host: str = "0.0.0.0"
    api_port: int = 8000
    debug: bool = False
    
    # reCAPTCHA Configuration
    recaptcha_secret_key: Optional[str] = None
    recaptcha_site_key: Optional[str] = None
    recaptcha_api_url: str = "https://www.google.com/recaptcha/api/siteverify"
    recaptcha_timeout: int = 10
    
    # Math CAPTCHA Configuration
    math_captcha_difficulty: str = "medium"  # easy, medium, hard
    math_captcha_timeout: int = 300  # 5 minutes
    
    # Image CAPTCHA Configuration
    image_captcha_size: int = 5
    image_captcha_font_size: int = 60
    image_captcha_width: int = 250
    image_captcha_height: int = 100
    image_captcha_timeout: int = 600  # 10 minutes
    
    class Config:
        env_file = ".env"
        case_sensitive = False


# Global settings instance
settings = Settings()
