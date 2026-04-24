"""
reCAPTCHA Component
Handles Google reCAPTCHA v2/v3 verification
"""

import aiohttp
from typing import Tuple, Optional
from app.config import settings


class ReCaptchaComponent:
    """
    Google reCAPTCHA integration
    Verifies reCAPTCHA tokens from frontend
    """
    
    def __init__(self):
        self.api_url = settings.recaptcha_api_url
        self.secret_key = settings.recaptcha_secret_key
        self.timeout = settings.recaptcha_timeout
    
    async def verify(self, token: str, remote_ip: Optional[str] = None) -> Tuple[bool, Optional[float]]:
        """
        Verify reCAPTCHA token with Google servers
        
        Args:
            token: reCAPTCHA token from frontend
            remote_ip: User's IP address (optional)
            
        Returns:
            Tuple of (is_valid, score) - score is None for v2
        """
        if not self.secret_key:
            raise ValueError("reCAPTCHA secret key not configured")
        
        payload = {
            "secret": self.secret_key,
            "response": token,
        }
        
        if remote_ip:
            payload["remoteip"] = remote_ip
        
        try:
            async with aiohttp.ClientSession() as session:
                async with session.post(
                    self.api_url,
                    data=payload,
                    timeout=aiohttp.ClientTimeout(total=self.timeout),
                ) as response:
                    data = await response.json()
                    
                    if not data.get("success"):
                        return False, None
                    
                    # Extract score (v3) if available
                    score = data.get("score")
                    return True, score
        
        except Exception as e:
            print(f"Error verifying reCAPTCHA: {str(e)}")
            return False, None
    
    def is_configured(self) -> bool:
        """Check if reCAPTCHA is properly configured"""
        return bool(self.secret_key)


# Global instance
recaptcha = ReCaptchaComponent()
