"""
Test suite for Image CAPTCHA component
"""

import pytest
from app.components import image_captcha


class TestImageCaptcha:
    """Test Image CAPTCHA component"""
    
    def test_generate_default(self):
        """Test generating CAPTCHA with default settings"""
        captcha_id, image_base64 = image_captcha.generate()
        assert captcha_id
        assert image_base64
        assert image_base64.startswith("iVBOR") or "base64" in str(type(image_base64))
    
    def test_generate_custom_size(self):
        """Test generating CAPTCHA with custom size"""
        captcha_id, image_base64 = image_captcha.generate(size=8)
        assert captcha_id
        assert image_base64
    
    def test_generate_custom_dimensions(self):
        """Test generating CAPTCHA with custom dimensions"""
        captcha_id, image_base64 = image_captcha.generate(
            width=300,
            height=150,
        )
        assert captcha_id
        assert image_base64
    
    def test_verify_correct_answer(self):
        """Test verifying correct answer"""
        captcha_id, image_base64 = image_captcha.generate()
        
        # Get the correct answer
        captcha = image_captcha.captchas[captcha_id]
        correct_answer = captcha["answer"]
        
        # Verify with correct answer
        result = image_captcha.verify(captcha_id, correct_answer)
        assert result is True
    
    def test_verify_incorrect_answer(self):
        """Test verifying incorrect answer"""
        captcha_id, image_base64 = image_captcha.generate()
        
        # Verify with incorrect answer
        result = image_captcha.verify(captcha_id, "WRONG")
        assert result is False
    
    def test_verify_case_insensitive(self):
        """Test that verification is case-insensitive"""
        captcha_id, image_base64 = image_captcha.generate()
        
        # Get the correct answer
        captcha = image_captcha.captchas[captcha_id]
        correct_answer = captcha["answer"].upper()
        
        # Verify with uppercase answer (should work)
        result = image_captcha.verify(captcha_id, correct_answer)
        assert result is True
