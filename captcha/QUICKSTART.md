# FastAPI CAPTCHA Service - Setup & Usage Guide

## 🚀 Quick Start (2 minutes)

### Step 1: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 2: Configure Environment
```bash
cp .env.example .env
# Edit .env with your settings if needed
```

### Step 3: Start the Server
```bash
python -m uvicorn app.main:app --reload
```

The server will run at `http://localhost:8000`

### Step 4: Access API Documentation
Open in browser:
- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

---

## 📋 Project Overview

This is a **Reusable Component** for CAPTCHA/reCAPTCHA verification built with FastAPI.

### What are Reusable Components?

Reusable components are modular, standalone pieces of code that can be:
- ✅ Used independently in any FastAPI project
- ✅ Imported and integrated into existing applications
- ✅ Extended and customized for specific needs
- ✅ Tested separately
- ✅ Deployed as microservices

### Why This Project is a Great Reusable Component

1. **Modular Design**: Each CAPTCHA type is in its own module
2. **No Dependencies on External Apps**: Works standalone
3. **Clear API**: Simple endpoints for integration
4. **Easy Integration**: Just import and use
5. **Well Documented**: Comprehensive examples included

---

## 🏗️ Project Architecture

```
captcha/
├── app/
│   ├── components/          # Reusable CAPTCHA logic (core)
│   │   ├── math_captcha.py     # Math CAPTCHA generator/verifier
│   │   ├── image_captcha.py    # Image CAPTCHA generator/verifier
│   │   └── recaptcha.py        # Google reCAPTCHA integration
│   ├── models/              # Data models (request/response)
│   │   └── captcha.py
│   ├── routes/              # API endpoints
│   │   ├── health.py
│   │   ├── math_captcha.py
│   │   ├── image_captcha.py
│   │   └── recaptcha.py
│   ├── config/              # Configuration
│   │   └── settings.py
│   └── main.py              # FastAPI app factory
├── tests/                   # Test suite
├── example_client.py        # Example usage
└── quickstart.py            # Setup script
```

### Key Components

#### 1. **Math CAPTCHA** (`app/components/math_captcha.py`)
- Generates random math problems
- Supports difficulty levels: easy, medium, hard
- Automatic expiration after 5 minutes
- Max 3 verification attempts

#### 2. **Image CAPTCHA** (`app/components/image_captcha.py`)
- Generates distorted text images
- Customizable size and dimensions
- Adds noise and random lines for security
- 10-minute expiration

#### 3. **reCAPTCHA** (`app/components/recaptcha.py`)
- Integrates with Google reCAPTCHA
- Async verification
- Support for v2 and v3 (with score)

---

## 🔧 Using as a Reusable Component

### In Your FastAPI App

#### Option 1: Import Components Directly

```python
from fastapi import FastAPI
from app.components import math_captcha, image_captcha

app = FastAPI()

# Generate math CAPTCHA
@app.get("/create-challenge")
async def create_challenge():
    captcha_id, question = math_captcha.generate(difficulty="medium")
    return {"captcha_id": captcha_id, "question": question}

# Verify math CAPTCHA
@app.post("/verify-challenge")
async def verify_challenge(captcha_id: str, answer: int):
    is_valid = math_captcha.verify(captcha_id, answer)
    return {"valid": is_valid}
```

#### Option 2: Include API Routers

```python
from fastapi import FastAPI
from app.routes import math_router, image_router, recaptcha_router

app = FastAPI()

# Include all CAPTCHA routes
app.include_router(math_router, prefix="/api/captcha")
app.include_router(image_router, prefix="/api/captcha")
app.include_router(recaptcha_router, prefix="/api/captcha")
```

#### Option 3: Custom Middleware

```python
from fastapi import FastAPI, HTTPException, status
from app.components import image_captcha

app = FastAPI()

async def require_captcha_verification(captcha_id: str, answer: str):
    """Verify CAPTCHA before processing request"""
    if not image_captcha.verify(captcha_id, answer):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="CAPTCHA verification failed"
        )
```

---

## 📚 API Usage Examples

### Example 1: Math CAPTCHA Flow

```bash
# 1. Generate CAPTCHA
curl -X POST http://localhost:8000/api/captcha/math/generate \
  -H "Content-Type: application/json" \
  -d '{"difficulty": "medium"}'

# Response:
# {
#   "captcha_id": "550e8400-e29b-41d4-a716-446655440000",
#   "question": "What is 45 + 23?",
#   "status": "success"
# }

# 2. Verify answer
curl -X POST http://localhost:8000/api/captcha/math/verify \
  -H "Content-Type: application/json" \
  -d {
#   "captcha_id": "550e8400-e29b-41d4-a716-446655440000",
#   "answer": 68
# }

# Response:
# {
#   "status": "success",
#   "message": "CAPTCHA verified successfully",
#   "is_valid": true
# }
```

### Example 2: Image CAPTCHA Flow

```bash
# 1. Generate image CAPTCHA
curl -X POST http://localhost:8000/api/captcha/image/generate \
  -H "Content-Type: application/json" \
  -d '{"size": 5, "width": 250, "height": 100}'

# Response:
# {
#   "captcha_id": "550e8400-e29b-41d4-a716-446655440001",
#   "image_base64": "iVBORw0KGgoAAAANSUhEUgAAA...",
#   "status": "success"
# }

# 2. Verify text
curl -X POST http://localhost:8000/api/captcha/image/verify \
  -H "Content-Type: application/json" \
  -d '{
#   "captcha_id": "550e8400-e29b-41d4-a716-446655440001",
#   "answer": "ABC123"
# }

# Response:
# {
#   "status": "success",
#   "is_valid": true
# }
```

---

## 🧪 Testing

### Run All Tests
```bash
pytest tests/ -v
```

### Run Specific Test
```bash
pytest tests/test_math_captcha.py -v
```

### Run with Coverage
```bash
pytest tests/ --cov=app --cov-report=html
```

---

## 🎯 Common Integration Scenarios

### Scenario 1: Protect Form Submission

```python
@app.post("/submit-form")
async def submit_form(form_data: dict):
    # User must solve CAPTCHA first
    captcha_id = form_data.get("captcha_id")
    captcha_answer = form_data.get("captcha_answer")
    
    if not image_captcha.verify(captcha_id, captcha_answer):
        raise HTTPException(status_code=403, detail="Invalid CAPTCHA")
    
    # Process form...
    return {"status": "success"}
```

### Scenario 2: Rate Limiting with CAPTCHA

```python
from slowapi import Limiter

@app.post("/login")
@limiter.limit("5/minute")
async def login(username: str, password: str):
    # After 3 failed attempts, require CAPTCHA
    # Generate CAPTCHA and return to user
    return {"require_captcha": True}
```

### Scenario 3: Progressive CAPTCHA Difficulty

```python
def get_captcha_difficulty(failed_attempts: int) -> str:
    if failed_attempts < 1:
        return "easy"
    elif failed_attempts < 3:
        return "medium"
    else:
        return "hard"

@app.post("/create-captcha")
async def create_captcha(failed_attempts: int = 0):
    difficulty = get_captcha_difficulty(failed_attempts)
    captcha_id, question = math_captcha.generate(difficulty=difficulty)
    return {"captcha_id": captcha_id, "question": question}
```

---

## 🔒 Security Best Practices

### 1. **Store CAPTCHA Results**
Don't rely on client-side data:
```python
# Good: Store in database/cache
db.save_captcha_attempt(user_id, captcha_id, verified=True)

# Bad: Trust client-provided verification
if request.json.get("is_verified"):  # ❌ Not secure
```

### 2. **Set Appropriate Timeouts**
```python
MATH_CAPTCHA_TIMEOUT = 300  # 5 minutes
IMAGE_CAPTCHA_TIMEOUT = 600  # 10 minutes
```

### 3. **Use HTTPS in Production**
```python
# In .env
DEBUG=false
```

### 4. **Configure CORS Properly**
```python
app.add_middleware(
    CORSMiddleware,
    allow_origins=["https://yourdomain.com"],  # Specific domain
    allow_credentials=True,
    allow_methods=["POST"],
)
```

### 5. **Rate Limit CAPTCHA Generation**
```python
@limiter.limit("10/minute")
@app.post("/api/captcha/math/generate")
```

---

## 📦 Deployment

### Docker Deployment
```dockerfile
FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0"]
```

### Run with Docker
```bash
docker build -t captcha-service .
docker run -p 8000:8000 captcha-service
```

### Docker Compose
```yaml
version: '3'
services:
  captcha:
    build: .
    ports:
      - "8000:8000"
    environment:
      - DEBUG=false
    env_file:
      - .env
```

---

## 🛠️ Troubleshooting

### Issue: "Module not found"
```bash
# Solution: Install in development mode
pip install -e .
```

### Issue: PIL/Pillow import error
```bash
# Solution: Install system dependencies
sudo apt-get install python3-dev libjpeg-dev
pip install Pillow
```

### Issue: Font not found for Image CAPTCHA
```bash
# Solution: Install fonts
# Ubuntu/Debian
sudo apt-get install fonts-dejavu

# macOS
brew install font-dejavu
```

### Issue: reCAPTCHA not working
```
1. Verify RECAPTCHA_SECRET_KEY in .env
2. Check Google reCAPTCHA console for valid keys
3. Ensure network connectivity to Google servers
```

---

## 📞 Getting Help

### View API Documentation
- Visit `http://localhost:8000/docs` while server is running

### Check Examples
- See `example_client.py` for client implementation
- See `INTEGRATION_GUIDE.md` for advanced usage

### Run Tests
```bash
pytest tests/ -v -s
```

---

## 🎓 Learning Resources

### FastAPI
- [FastAPI Official Docs](https://fastapi.tiangolo.com/)
- [Pydantic Documentation](https://docs.pydantic.dev/)

### CAPTCHA Security
- [OWASP CAPTCHA Guidelines](https://owasp.org/www-community/attacks/Brute_force_attack)
- [reCAPTCHA Documentation](https://developers.google.com/recaptcha)

### Testing
- [Pytest Documentation](https://pytest.org/)
- [FastAPI Testing](https://fastapi.tiangolo.com/tutorial/testing/)

---

## 📄 License

MIT License - See LICENSE file for details

---

**Happy CAPTCHA'ing! 🎉**

For more information, see:
- `README.md` - Full documentation
- `INTEGRATION_GUIDE.md` - Advanced integration examples
- `example_client.py` - Working examples
