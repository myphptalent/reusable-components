"""
Test suite for FastAPI routes
"""

import pytest
from fastapi.testclient import TestClient
from app.main import create_app


@pytest.fixture
def client():
    """Create test client"""
    app = create_app()
    return TestClient(app)


class TestHealthRoutes:
    """Test health check routes"""
    
    def test_health_check(self, client):
        """Test health check endpoint"""
        response = client.get("/health")
        assert response.status_code == 200
        data = response.json()
        assert data["status"] == "healthy"
        assert data["service"] == "captcha-service"
    
    def test_root_endpoint(self, client):
        """Test root endpoint"""
        response = client.get("/")
        assert response.status_code == 200
        data = response.json()
        assert "message" in data
        assert "version" in data


class TestMathCaptchaRoutes:
    """Test Math CAPTCHA routes"""
    
    def test_generate_math_captcha(self, client):
        """Test generating math CAPTCHA"""
        response = client.post(
            "/api/captcha/math/generate",
            json={"difficulty": "easy"},
        )
        assert response.status_code == 200
        data = response.json()
        assert "captcha_id" in data
        assert "question" in data
        assert data["status"] == "success"
    
    def test_verify_math_captcha(self, client):
        """Test verifying math CAPTCHA"""
        # First generate
        gen_response = client.post(
            "/api/captcha/math/generate",
            json={"difficulty": "easy"},
        )
        assert gen_response.status_code == 200
        captcha_id = gen_response.json()["captcha_id"]
        
        # Then verify with wrong answer
        ver_response = client.post(
            "/api/captcha/math/verify",
            json={"captcha_id": captcha_id, "answer": 999},
        )
        assert ver_response.status_code == 200
        data = ver_response.json()
        assert data["is_valid"] is False


class TestImageCaptchaRoutes:
    """Test Image CAPTCHA routes"""
    
    def test_generate_image_captcha(self, client):
        """Test generating image CAPTCHA"""
        response = client.post(
            "/api/captcha/image/generate",
            json={"size": 5, "width": 250, "height": 100},
        )
        assert response.status_code == 200
        data = response.json()
        assert "captcha_id" in data
        assert "image_base64" in data
        assert data["status"] == "success"
    
    def test_verify_image_captcha(self, client):
        """Test verifying image CAPTCHA"""
        # First generate
        gen_response = client.post(
            "/api/captcha/image/generate",
            json={"size": 5, "width": 250, "height": 100},
        )
        assert gen_response.status_code == 200
        captcha_id = gen_response.json()["captcha_id"]
        
        # Then verify with wrong answer
        ver_response = client.post(
            "/api/captcha/image/verify",
            json={"captcha_id": captcha_id, "answer": "WRONG"},
        )
        assert ver_response.status_code == 200
        data = ver_response.json()
        assert data["is_valid"] is False
