"""
Integration guide for using CAPTCHA components in other projects
"""

# Example 1: Using Math CAPTCHA in a FastAPI app
# ==================================================

from fastapi import FastAPI
from app.components import math_captcha
from app.models import MathCaptchaResponse

app = FastAPI()


@app.post("/generate-challenge")
async def generate_challenge() -> MathCaptchaResponse:
    """Generate a math challenge for user"""
    captcha_id, question = math_captcha.generate(difficulty="medium")
    
    # Store captcha_id in session or database for later verification
    return MathCaptchaResponse(
        captcha_id=captcha_id,
        question=question,
    )


@app.post("/verify-challenge/{captcha_id}")
async def verify_challenge(captcha_id: str, user_answer: int) -> dict:
    """Verify user's answer"""
    is_valid = math_captcha.verify(captcha_id, user_answer)
    
    if is_valid:
        # Grant access or permission
        return {"valid": True, "message": "Verification successful"}
    else:
        return {"valid": False, "message": "Invalid answer"}


# Example 2: Using Image CAPTCHA with file storage
# ==================================================

from app.components import image_captcha
import json


def save_captcha_session(captcha_id: str, user_id: str):
    """Save CAPTCHA session to file"""
    sessions = {}
    try:
        with open("captcha_sessions.json") as f:
            sessions = json.load(f)
    except FileNotFoundError:
        pass
    
    sessions[captcha_id] = {"user_id": user_id}
    
    with open("captcha_sessions.json", "w") as f:
        json.dump(sessions, f)


def verify_captcha_session(captcha_id: str, user_answer: str) -> bool:
    """Verify CAPTCHA and clean up session"""
    is_valid = image_captcha.verify(captcha_id, user_answer)
    
    if is_valid:
        # Clean up session
        try:
            with open("captcha_sessions.json") as f:
                sessions = json.load(f)
            if captcha_id in sessions:
                del sessions[captcha_id]
            with open("captcha_sessions.json", "w") as f:
                json.dump(sessions, f)
        except FileNotFoundError:
            pass
    
    return is_valid


# Example 3: Using reCAPTCHA with async verification
# ===================================================

from fastapi import Request
from app.components import recaptcha


@app.post("/form-submit")
async def submit_form(request: Request):
    """Form submission with reCAPTCHA verification"""
    data = await request.json()
    token = data.get("recaptcha_token")
    
    # Verify reCAPTCHA
    is_valid, score = await recaptcha.verify(token, request.client.host)
    
    if is_valid and (score is None or score > 0.5):
        # Process form
        return {"status": "success", "message": "Form submitted"}
    else:
        return {"status": "error", "message": "reCAPTCHA verification failed"}


# Example 4: Middleware for CAPTCHA protection
# ================================================

from fastapi import HTTPException, status
from functools import wraps


async def require_captcha(captcha_id: str, answer: str):
    """Middleware to require CAPTCHA verification"""
    is_valid = image_captcha.verify(captcha_id, answer)
    
    if not is_valid:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="CAPTCHA verification failed",
        )


# Example 5: Custom CAPTCHA logic
# ================================

def create_protected_endpoint():
    """Create endpoint with CAPTCHA protection"""
    
    @app.post("/protected-action")
    async def protected_action(data: dict):
        """Action that requires CAPTCHA"""
        
        # User gets challenge
        captcha_id, image_base64 = image_captcha.generate()
        
        # Return challenge to user
        return {
            "captcha_id": captcha_id,
            "image": image_base64,
            "message": "Please verify CAPTCHA to continue",
        }


# Example 6: Batch verification
# ==============================

def verify_batch_captchas(verifications: list) -> dict:
    """Verify multiple CAPTCHAs at once"""
    results = {}
    
    for item in verifications:
        if item["type"] == "math":
            is_valid = math_captcha.verify(item["captcha_id"], item["answer"])
        elif item["type"] == "image":
            is_valid = image_captcha.verify(item["captcha_id"], item["answer"])
        else:
            is_valid = False
        
        results[item["captcha_id"]] = is_valid
    
    return results


# Example 7: Monitoring and cleanup
# ==================================

import asyncio


async def periodic_cleanup():
    """Periodically clean up expired CAPTCHAs"""
    while True:
        await asyncio.sleep(300)  # Every 5 minutes
        math_captcha.cleanup_expired()
        image_captcha.cleanup_expired()
        print("Cleaned up expired CAPTCHAs")


# Run cleanup in background
@app.on_event("startup")
async def startup():
    """Start background tasks"""
    asyncio.create_task(periodic_cleanup())


if __name__ == "__main__":
    import uvicorn
    
    uvicorn.run(app, host="0.0.0.0", port=8000)
