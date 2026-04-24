"""
Test suite for Math CAPTCHA component
"""

import pytest
from app.components import math_captcha


class TestMathCaptcha:
    """Test Math CAPTCHA component"""
    
    def test_generate_easy(self):
        """Test generating easy difficulty CAPTCHA"""
        captcha_id, question = math_captcha.generate(difficulty="easy")
        assert captcha_id
        assert question
        assert "?" in question
    
    def test_generate_medium(self):
        """Test generating medium difficulty CAPTCHA"""
        captcha_id, question = math_captcha.generate(difficulty="medium")
        assert captcha_id
        assert question
        assert "?" in question
    
    def test_generate_hard(self):
        """Test generating hard difficulty CAPTCHA"""
        captcha_id, question = math_captcha.generate(difficulty="hard")
        assert captcha_id
        assert question
        assert "?" in question
    
    def test_verify_correct_answer(self):
        """Test verifying correct answer"""
        # Generate CAPTCHA
        captcha_id, question = math_captcha.generate(difficulty="easy")
        
        # Get the correct answer (this is a simple mock for testing)
        # In real scenario, we would extract from the component
        captcha = math_captcha.captchas[captcha_id]
        correct_answer = captcha["answer"]
        
        # Verify with correct answer
        result = math_captcha.verify(captcha_id, correct_answer)
        assert result is True
    
    def test_verify_incorrect_answer(self):
        """Test verifying incorrect answer"""
        captcha_id, question = math_captcha.generate(difficulty="easy")
        
        # Verify with incorrect answer
        result = math_captcha.verify(captcha_id, 999)
        assert result is False
    
    def test_verify_expired_captcha(self):
        """Test verifying expired CAPTCHA"""
        from datetime import datetime, timedelta
        
        captcha_id, question = math_captcha.generate(difficulty="easy")
        
        # Mark as expired
        math_captcha.captchas[captcha_id]["expiry"] = datetime.now() - timedelta(seconds=1)
        
        # Try to verify
        result = math_captcha.verify(captcha_id, 10)
        assert result is False
    
    def test_verify_max_attempts_exceeded(self):
        """Test max attempts exceeded"""
        captcha_id, question = math_captcha.generate(difficulty="easy")
        
        # Attempt 4 wrong answers (max is 3)
        for _ in range(4):
            math_captcha.verify(captcha_id, 999)
        
        assert captcha_id not in math_captcha.captchas
