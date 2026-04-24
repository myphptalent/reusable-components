# FastAPI CAPTCHA/reCAPTCHA Service

A reusable, production-ready CAPTCHA component library built with FastAPI. This project provides multiple CAPTCHA implementations including Math CAPTCHA, Image CAPTCHA, and Google reCAPTCHA integration.

## Features

### 1. **Math CAPTCHA**
- Random arithmetic problems (addition, subtraction, multiplication)
- Configurable difficulty levels (easy, medium, hard)
- Automatic expiration of challenges
- Maximum attempt limits

### 2. **Image CAPTCHA**
- Randomly generated text on distorted images
- Configurable text length and image dimensions
- Noise and distortion for security
- Case-insensitive verification

### 3. **Google reCAPTCHA Integration**
- Support for reCAPTCHA v2/v3
- Asynchronous verification with Google servers
- Score-based verification for v3

## Project Structure

```
captcha/
├── app/
│   ├── components/          # Reusable CAPTCHA components
│   │   ├── math_captcha.py
│   │   ├── image_captcha.py
│   │   └── recaptcha.py
│   ├── models/              # Pydantic models
│   │   └── captcha.py
│   ├── routes/              # API endpoints
│   │   ├── health.py
│   │   ├── math_captcha.py
│   │   ├── image_captcha.py
│   │   └── recaptcha.py
│   ├── config/              # Configuration
│   │   └── settings.py
│   ├── main.py              # FastAPI application
│   └── __init__.py
├── tests/                   # Test suite
│   ├── test_math_captcha.py
│   ├── test_image_captcha.py
│   ├── test_routes.py
│   └── conftest.py
├── requirements.txt         # Dependencies
├── .env.example             # Environment variables example
├── .gitignore
└── README.md
```

## Installation

### 1. Clone or Create Project

```bash
cd captcha
```

### 2. Create Virtual Environment

```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment

```bash
cp .env.example .env
# Edit .env with your configuration
```

## Configuration

Edit `.env` file with your settings:

```env
# API Server
API_HOST=0.0.0.0
API_PORT=8000
DEBUG=true

# reCAPTCHA (Google)
RECAPTCHA_SECRET_KEY=your_recaptcha_secret_key_here
RECAPTCHA_SITE_KEY=your_recaptcha_site_key_here

# Math CAPTCHA
MATH_CAPTCHA_DIFFICULTY=medium

# Image CAPTCHA
IMAGE_CAPTCHA_SIZE=5
IMAGE_CAPTCHA_FONT_SIZE=60
```

## Usage

### Running the Server

```bash
# Using uvicorn directly
uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload

# Or using Python module
python -m uvicorn app.main:app --reload
```

The server will start at `http://localhost:8000`

### API Documentation

Interactive API documentation available at:
- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

### Frontend Demo

A simple React frontend is included in `frontend/`. It demonstrates all three CAPTCHA types (Math, Image, reCAPTCHA).

To run the frontend:

```bash
cd frontend
npm install
npm run dev
```

Open http://localhost:5173

Make sure the backend is running and update `frontend/.env` as needed (VITE_API_BASE).

## API Endpoints

### Health Check

```http
GET /health
```

**Response:**
```json
{
  "status": "healthy",
  "service": "captcha-service",
  "version": "1.0.0",
  "message": "CAPTCHA service is running"
}
```

### Math CAPTCHA

#### Generate Math CAPTCHA

```http
POST /api/captcha/math/generate
Content-Type: application/json

{
  "difficulty": "medium"
}
```

**Response:**
```json
{
  "captcha_id": "uuid-string",
  "question": "What is 45 + 23?",
  "status": "success",
  "message": "Math CAPTCHA generated successfully"
}
```

#### Verify Math CAPTCHA

```http
POST /api/captcha/math/verify
Content-Type: application/json

{
  "captcha_id": "uuid-string",
  "answer": 68
}
```

**Response:**
```json
{
  "status": "success",
  "message": "CAPTCHA verified successfully",
  "is_valid": true
}
```

### Image CAPTCHA

#### Generate Image CAPTCHA

```http
POST /api/captcha/image/generate
Content-Type: application/json

{
  "size": 5,
  "width": 250,
  "height": 100
}
```

**Response:**
```json
{
  "captcha_id": "uuid-string",
  "image_base64": "iVBORw0KGgoAAAANSUhEUgAAA...",
  "status": "success",
  "message": "Image CAPTCHA generated successfully"
}
```

#### Verify Image CAPTCHA

```http
POST /api/captcha/image/verify
Content-Type: application/json

{
  "captcha_id": "uuid-string",
  "answer": "ABC123"
}
```

**Response:**
```json
{
  "status": "success",
  "message": "CAPTCHA verified successfully",
  "is_valid": true
}
```

### reCAPTCHA

#### Verify reCAPTCHA Token

```http
POST /api/captcha/recaptcha/verify
Content-Type: application/json

{
  "token": "reCAPTCHA_token_from_frontend"
}
```

**Response:**
```json
{
  "status": "success",
  "message": "reCAPTCHA verified successfully",
  "is_valid": true,
  "score": 0.9
}
```

## Using as a Reusable Component

You can import and use the CAPTCHA components in your own FastAPI application:

### Math CAPTCHA Component

```python
from app.components import math_captcha

# Generate CAPTCHA
captcha_id, question = math_captcha.generate(difficulty="medium")

# Verify answer
is_valid = math_captcha.verify(captcha_id, answer=68)
```

### Image CAPTCHA Component

```python
from app.components import image_captcha

# Generate CAPTCHA
captcha_id, image_base64 = image_captcha.generate(size=5)

# Verify answer
is_valid = image_captcha.verify(captcha_id, "ABC123")
```

### reCAPTCHA Component

```python
from app.components import recaptcha

# Verify token
is_valid, score = await recaptcha.verify(token)
```

### Integrate in Your FastAPI App

```python
from fastapi import FastAPI
from app.routes import (
    math_router,
    image_router,
    recaptcha_router,
)

app = FastAPI()

# Include routers
app.include_router(math_router, prefix="/api/captcha")
app.include_router(image_router, prefix="/api/captcha")
app.include_router(recaptcha_router, prefix="/api/captcha")
```

## Testing

### Run Tests

```bash
# Run all tests
pytest

# Run specific test file
pytest tests/test_math_captcha.py

# Run with coverage
pytest --cov=app tests/
```

### Test Coverage

```bash
pytest --cov=app --cov-report=html tests/
# Open htmlcov/index.html in browser
```

## Security Features

1. **Automatic Expiration**: CAPTCHAs expire after configured timeout
2. **Attempt Limiting**: Maximum attempts prevented brute force attacks
3. **Session Isolation**: Each CAPTCHA is independent
4. **CORS Support**: Configurable cross-origin requests
5. **IP Tracking**: reCAPTCHA tracks user IP address

## Performance

- **Math CAPTCHA**: ~1ms generation, instant verification
- **Image CAPTCHA**: ~50-100ms generation (includes image rendering)
- **reCAPTCHA**: ~200-500ms (depends on Google servers)

## Customization

### Custom Math Operators

Edit `app/components/math_captcha.py`:

```python
operator = random.choice(["+", "-", "*", "/"])  # Add division
```

### Custom Image Font

Edit `app/components/image_captcha.py`:

```python
font = ImageFont.truetype("/path/to/custom/font.ttf", font_size)
```

### Custom Difficulty Levels

Edit `app/config/settings.py`:

```python
math_captcha_difficulty: str = "expert"  # Add new level
```

## Troubleshooting

### ImportError for PIL

```bash
pip install Pillow
```

### reCAPTCHA Not Working

1. Ensure `RECAPTCHA_SECRET_KEY` is set in `.env`
2. Verify keys with Google reCAPTCHA console
3. Check network connectivity

### Image CAPTCHA Font Issues

Install fonts on your system:

```bash
# Ubuntu/Debian
sudo apt-get install fonts-dejavu

# macOS
brew install font-dejavu
```

## Production Deployment

### Using Gunicorn

```bash
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:8000 app.main:app
```

### Using Docker

Create `Dockerfile`:

```dockerfile
FROM python:3.11-slim

WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0"]
```

Build and run:

```bash
docker build -t captcha-service .
docker run -p 8000:8000 captcha-service
```

## Best Practices

1. **Store CAPTCHA results securely** in Redis/database for production
2. **Implement rate limiting** on endpoints
3. **Use HTTPS** in production
4. **Monitor expiration** of old CAPTCHAs
5. **Log verification attempts** for security audit
6. **Set appropriate timeouts** based on use case

## Contributing

1. Fork the repository
2. Create feature branch
3. Make changes and add tests
4. Submit pull request

## License

MIT License - See LICENSE file for details

## Support

For issues and questions:
- GitHub Issues
- Email: support@example.com
- Documentation: Full API docs available at `/docs`

## Version History

### v1.0.0 (Current)
- Initial release
- Math CAPTCHA support
- Image CAPTCHA support
- reCAPTCHA integration
- Full test coverage
- API documentation

---

**Built with ❤️ using FastAPI**
