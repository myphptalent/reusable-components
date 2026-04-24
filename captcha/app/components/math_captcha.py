"""
Math CAPTCHA Component
Generates and verifies mathematical CAPTCHA challenges
"""

import random
import uuid
from datetime import datetime, timedelta
from typing import Dict, Tuple, Optional
from app.config import settings


class MathCaptchaComponent:
    """
    Math CAPTCHA generator and verifier
    Generates random math problems with configurable difficulty
    """
    
    def __init__(self):
        self.captchas: Dict[str, Dict] = {}
        self.difficulty_levels = {
            "easy": {"min": 1, "max": 10},
            "medium": {"min": 10, "max": 100},
            "hard": {"min": 100, "max": 1000},
        }
    
    def generate(self, difficulty: str = "medium") -> Tuple[str, str]:
        """
        Generate a math CAPTCHA challenge
        
        Args:
            difficulty: Level of difficulty (easy, medium, hard)
            
        Returns:
            Tuple of (captcha_id, question)
        """
        if difficulty not in self.difficulty_levels:
            difficulty = "medium"
        
        limits = self.difficulty_levels[difficulty]
        num1 = random.randint(limits["min"], limits["max"])
        num2 = random.randint(limits["min"], limits["max"])
        operator = random.choice(["+", "-", "*"])
        
        # Calculate answer
        if operator == "+":
            answer = num1 + num2
        elif operator == "-":
            answer = num1 - num2
        else:  # *
            answer = num1 * num2
        
        # Create question
        question = f"What is {num1} {operator} {num2}?"
        
        # Generate captcha ID and store
        captcha_id = str(uuid.uuid4())
        expiry = datetime.now() + timedelta(seconds=settings.math_captcha_timeout)
        
        self.captchas[captcha_id] = {
            "answer": answer,
            "expiry": expiry,
            "attempts": 0,
        }
        
        return captcha_id, question
    
    def verify(self, captcha_id: str, answer: int) -> bool:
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
        
        # Verify answer
        is_valid = captcha["answer"] == answer
        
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
math_captcha = MathCaptchaComponent()
