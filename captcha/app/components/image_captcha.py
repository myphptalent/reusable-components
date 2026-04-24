"""
Image CAPTCHA Component
Generates and verifies image-based CAPTCHA challenges
"""

import random
import uuid
import base64
import io
from datetime import datetime, timedelta
from typing import Dict, Tuple, Optional
from PIL import Image, ImageDraw, ImageFont
from app.config import settings


class ImageCaptchaComponent:
    """
    Image CAPTCHA generator and verifier
    Generates random text images with noise for CAPTCHA verification
    """
    
    def __init__(self):
        self.captchas: Dict[str, Dict] = {}
        self.characters = "ABCDEFGHIJKLMNOPQRSTUVWXYZ23456789"
    
    def _draw_text_with_noise(
        self,
        image: Image.Image,
        text: str,
        font_size: int,
        width: int,
        height: int,
    ) -> None:
        """
        Draw text on image with noise and distortion
        
        Args:
            image: PIL Image object
            text: Text to draw
            font_size: Size of font
            width: Image width
            height: Image height
        """
        draw = ImageDraw.Draw(image)
        
        # Try to use default font, fallback if not available
        try:
            font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", font_size)
        except:
            font = ImageFont.load_default()
        
        # Add noise lines
        for _ in range(random.randint(3, 5)):
            x1, y1 = random.randint(0, width), random.randint(0, height)
            x2, y2 = random.randint(0, width), random.randint(0, height)
            draw.line([(x1, y1), (x2, y2)], fill=(random.randint(0, 255), random.randint(0, 255), random.randint(0, 255)), width=2)
        
        # Add noise dots
        for _ in range(random.randint(30, 50)):
            x, y = random.randint(0, width), random.randint(0, height)
            draw.point((x, y), fill=(random.randint(0, 255), random.randint(0, 255), random.randint(0, 255)))
        
        # Draw text with random position and rotation effect
        text_bbox = draw.textbbox((0, 0), text, font=font)
        text_width = text_bbox[2] - text_bbox[0]
        text_height = text_bbox[3] - text_bbox[1]
        
        x = (width - text_width) // 2
        y = (height - text_height) // 2
        
        # Draw text with color
        text_color = (random.randint(0, 100), random.randint(0, 100), random.randint(0, 100))
        draw.text((x, y), text, font=font, fill=text_color)
    
    def generate(
        self,
        size: Optional[int] = None,
        width: Optional[int] = None,
        height: Optional[int] = None,
    ) -> Tuple[str, str]:
        """
        Generate an image CAPTCHA
        
        Args:
            size: Number of characters
            width: Image width
            height: Image height
            
        Returns:
            Tuple of (captcha_id, image_base64)
        """
        size = size or settings.image_captcha_size
        width = width or settings.image_captcha_width
        height = height or settings.image_captcha_height
        font_size = settings.image_captcha_font_size
        
        # Generate random text
        text = "".join(random.choice(self.characters) for _ in range(size))
        
        # Create image
        background_color = (
            random.randint(200, 255),
            random.randint(200, 255),
            random.randint(200, 255),
        )
        image = Image.new("RGB", (width, height), background_color)
        
        # Draw text with noise
        self._draw_text_with_noise(image, text, font_size, width, height)
        
        # Convert to base64
        buffer = io.BytesIO()
        image.save(buffer, format="PNG")
        image_base64 = base64.b64encode(buffer.getvalue()).decode()
        
        # Store CAPTCHA
        captcha_id = str(uuid.uuid4())
        expiry = datetime.now() + timedelta(seconds=settings.image_captcha_timeout)
        
        self.captchas[captcha_id] = {
            "answer": text.lower(),
            "expiry": expiry,
            "attempts": 0,
        }
        
        return captcha_id, image_base64
    
    def verify(self, captcha_id: str, answer: str) -> bool:
        """
        Verify a CAPTCHA answer
        
        Args:
            captcha_id: The CAPTCHA ID
            answer: The user's answer
            
        Returns:
            True if answer is correct, False otherwise
        """
        if captcha_id not in self.captchas:
            return False
        
        captcha = self.captchas[captcha_id]
        
        # Check expiry
        if datetime.now() > captcha["expiry"]:
            del self.captchas[captcha_id]
            return False
        
        # Check attempts (max 3)
        captcha["attempts"] += 1
        if captcha["attempts"] > 3:
            del self.captchas[captcha_id]
            return False
        
        # Verify answer (case-insensitive)
        is_valid = captcha["answer"] == answer.lower()
        
        if is_valid:
            del self.captchas[captcha_id]
        
        return is_valid
    
    def cleanup_expired(self):
        """Remove expired CAPTCHAs"""
        expired_ids = [
            cid for cid, data in self.captchas.items()
            if datetime.now() > data["expiry"]
        ]
        for cid in expired_ids:
            del self.captchas[cid]


# Global instance
image_captcha = ImageCaptchaComponent()
