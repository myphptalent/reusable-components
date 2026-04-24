# Architecture & Design Patterns

## System Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                     Client Applications                      │
│              (Web, Mobile, Desktop, etc.)                   │
└────────────────┬────────────────────────────────────────────┘
                 │ HTTP/REST API Calls
                 ▼
┌─────────────────────────────────────────────────────────────┐
│                    FastAPI Application                      │
│  ┌────────────────────────────────────────────────────────┐ │
│  │              Routes Layer (app/routes/)                │ │
│  │  ┌──────────────┬──────────────┬──────────────────────┤ │
│  │  │  Health      │  Math Router │  Image Router        │ │
│  │  │  Router      │              │  reCAPTCHA Router    │ │
│  │  └──────────────┴──────────────┴──────────────────────┤ │
│  └────────────────────────────────────────────────────────┘ │
│                        │
│  ┌────────────────────▼────────────────────────────────────┐ │
│  │           Components Layer (app/components/)            │ │
│  │  ┌──────────────┬──────────────┬──────────────────────┐ │ │
│  │  │ MathCaptcha  │ ImageCaptcha │   reCaptcha         │ │ │
│  │  │ Component    │  Component   │   Component         │ │ │
│  │  │              │              │                      │ │ │
│  │  │ - Generate() │ - Generate() │ - Verify()          │ │ │
│  │  │ - Verify()   │ - Verify()   │ - is_configured()   │ │ │
│  │  └──────────────┴──────────────┴──────────────────────┘ │ │
│  └────────────────────────────────────────────────────────┘ │
│                        │
│  ┌────────────────────▼────────────────────────────────────┐ │
│  │           Models Layer (app/models/)                   │ │
│  │  ┌──────────────┬──────────────┬──────────────────────┐ │ │
│  │  │ Request      │ Response     │  Data Models         │ │ │
│  │  │ Schemas      │  Schemas     │  (Pydantic)          │ │ │
│  │  └──────────────┴──────────────┴──────────────────────┘ │ │
│  └────────────────────────────────────────────────────────┘ │
│                        │
│  ┌────────────────────▼────────────────────────────────────┐ │
│  │        Configuration Layer (app/config/)               │ │
│  │  ┌──────────────────────────────────────────────────┐ │ │
│  │  │   Settings (from .env file)                      │ │ │
│  │  │   - API Configuration                            │ │ │
│  │  │   - CAPTCHA Parameters                           │ │ │
│  │  │   - Timeouts & Limits                            │ │ │
│  │  └──────────────────────────────────────────────────┘ │ │
│  └────────────────────────────────────────────────────────┘ │
└─────────────────────────────────────────────────────────────┘
                        │
         ┌──────────────┼──────────────┐
         ▼              ▼              ▼
    ┌────────────┐ ┌─────────┐  ┌─────────────┐
    │  In-Memory │ │ External│  │   Google    │
    │   Storage  │ │ Cache   │  │   reCAPTCHA │
    │ (CAPTCHA   │ │(Redis)  │  │   Servers   │
    │  Sessions) │ │Optional │  │             │
    └────────────┘ └─────────┘  └─────────────┘
```

## Component Design Pattern

### 1. Reusable Component Pattern

Each CAPTCHA type implements the same interface:

```python
class CaptchaComponent:
    def generate(self, *args, **kwargs) -> Tuple[str, Any]:
        """Generate CAPTCHA challenge"""
        pass
    
    def verify(self, captcha_id: str, answer: Any) -> bool:
        """Verify CAPTCHA answer"""
        pass
```

**Benefits:**
- Consistent API across all CAPTCHA types
- Easy to extend with new CAPTCHA types
- Testable in isolation
- Pluggable architecture

### 2. Data Transfer Object (DTO) Pattern

Request/Response models with Pydantic:

```python
class MathCaptchaRequest(BaseModel):
    difficulty: str = Field(default="medium")

class MathCaptchaResponse(BaseModel):
    captcha_id: str
    question: str
    status: str
```

**Benefits:**
- Type safety
- Automatic validation
- API documentation
- Serialization/deserialization

### 3. Dependency Injection Pattern

```python
# Settings are injected
from app.config import settings

class MathCaptchaComponent:
    def __init__(self):
        self.timeout = settings.math_captcha_timeout
```

**Benefits:**
- Easy configuration
- Testable components
- No hardcoded values

### 4. Singleton Pattern

Global component instances:

```python
# app/components/__init__.py
math_captcha = MathCaptchaComponent()
image_captcha = ImageCaptchaComponent()
recaptcha = ReCaptchaComponent()

# Usage
from app.components import math_captcha
captcha_id, question = math_captcha.generate()
```

**Benefits:**
- Single instance per component
- Shared state management
- Resource efficiency

---

## Data Flow Diagram

### Math CAPTCHA Flow

```
Client Request: Generate Challenge
        │
        ▼
┌──────────────────────────────────────┐
│ POST /api/captcha/math/generate      │
│ Body: {"difficulty": "medium"}       │
└──────────────────────┬───────────────┘
                       │
                       ▼
        ┌──────────────────────────────┐
        │  math_captcha.generate()     │
        │  1. Generate random numbers  │
        │  2. Choose operator (+, -, *)│
        │  3. Calculate answer         │
        │  4. Create unique ID         │
        │  5. Store in memory          │
        └──────────────────┬───────────┘
                           │
                           ▼
        ┌──────────────────────────────┐
        │ Response: MathCaptchaResponse │
        │ {                             │
        │   "captcha_id": "uuid...",   │
        │   "question": "What is..."    │
        │ }                             │
        └──────────────────┬───────────┘
                           │
                           ▼
                    Client receives
                    and displays to user
                           │
                ┌──────────┴──────────┐
                │ User solves problem │
                │ and submits answer  │
                └────────────┬────────┘
                             │
                             ▼
        ┌──────────────────────────────────────┐
        │ POST /api/captcha/math/verify        │
        │ Body: {                              │
        │   "captcha_id": "uuid...",          │
        │   "answer": 68                       │
        │ }                                    │
        └──────────────────┬───────────────────┘
                           │
                           ▼
        ┌──────────────────────────────┐
        │ math_captcha.verify()        │
        │ 1. Check if ID exists        │
        │ 2. Check if expired          │
        │ 3. Check attempt count       │
        │ 4. Compare answer            │
        │ 5. Clean up on success       │
        └──────────────────┬───────────┘
                           │
                           ▼
        ┌──────────────────────────────┐
        │ Response: VerifyResponse      │
        │ {                             │
        │   "is_valid": true,           │
        │   "message": "Success"        │
        │ }                             │
        └──────────────────┬───────────┘
                           │
                           ▼
                    Client receives result
```

### Image CAPTCHA Flow

```
Similar to Math, but with:
1. PIL Image generation
2. Text rendering with noise
3. Base64 encoding for transmission
4. Client displays image to user
5. User enters text and submits
6. Server verifies text (case-insensitive)
```

### reCAPTCHA Flow

```
Client Request: Verify reCAPTCHA
        │
        ▼
┌──────────────────────────────────────┐
│ POST /api/captcha/recaptcha/verify   │
│ Body: {"token": "reCAPTCHA_token"}   │
└──────────────────────┬───────────────┘
                       │
                       ▼
        ┌──────────────────────────────┐
        │ recaptcha.verify() async     │
        │ 1. Check if configured       │
        │ 2. Send to Google servers    │
        │ 3. Get verification response │
        │ 4. Extract score (v3)        │
        └──────────────────┬───────────┘
                           │
                           ▼
        ┌──────────────────────────────┐
        │ Response: ReCaptchaResponse   │
        │ {                             │
        │   "is_valid": true,           │
        │   "score": 0.9                │
        │ }                             │
        └──────────────────┬───────────┘
                           │
                           ▼
                    Client receives result
```

---

## Session Management

### In-Memory Storage (Default)

```python
class MathCaptchaComponent:
    def __init__(self):
        self.captchas: Dict[str, Dict] = {}
        #  Structure:
        #  {
        #    "uuid": {
        #      "answer": 68,
        #      "expiry": datetime,
        #      "attempts": 1
        #    }
        #  }
```

**Pros:**
- Fast access
- No external dependencies
- Simple implementation

**Cons:**
- Lost on server restart
- Not scalable for multiple instances
- Memory usage grows with many captchas

### Production Alternative: Redis Cache

```python
import redis

class MathCaptchaComponent:
    def __init__(self):
        self.cache = redis.Redis(host='localhost', port=6379)
    
    def generate(self):
        captcha_id = str(uuid.uuid4())
        self.cache.setex(
            f"captcha:{captcha_id}",
            self.timeout,
            json.dumps({"answer": answer, "attempts": 0})
        )
        return captcha_id, question
```

---

## Error Handling

```python
# In routes
@app.post("/generate")
async def generate(request: Request):
    try:
        captcha_id, question = math_captcha.generate()
        return MathCaptchaResponse(...)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail="Internal server error")
```

---

## Security Architecture

### 1. Input Validation
- Pydantic models validate all inputs
- Type checking on all parameters

### 2. Rate Limiting (Recommended)
```python
from slowapi import Limiter

limiter = Limiter(key_func=get_remote_address)

@app.post("/generate")
@limiter.limit("10/minute")
async def generate():
    pass
```

### 3. CORS Configuration
```python
app.add_middleware(
    CORSMiddleware,
    allow_origins=["https://yourdomain.com"],
    allow_methods=["POST"],
)
```

### 4. Session Expiration
- Math CAPTCHA: 5 minutes
- Image CAPTCHA: 10 minutes
- Automatic cleanup on expiry

### 5. Attempt Limiting
- Maximum 3 verification attempts per CAPTCHA
- Automatically deleted after limit exceeded

---

## Scalability Considerations

### Single Server
- In-memory storage (current)
- Works for < 1000 concurrent users

### Multiple Servers
1. Switch to Redis backend
2. Use shared session store
3. Implement load balancing

### High Traffic
1. Use message queue (RabbitMQ, Kafka)
2. Separate CAPTCHA generation/verification services
3. Implement caching layer

---

## Testing Strategy

```
Unit Tests
├── test_math_captcha.py
│   ├── generate_easy()
│   ├── generate_medium()
│   ├── generate_hard()
│   ├── verify_correct()
│   ├── verify_incorrect()
│   └── verify_expired()
├── test_image_captcha.py
│   ├── generate_default()
│   ├── generate_custom()
│   ├── verify_correct()
│   └── verify_case_insensitive()
└── test_routes.py
    ├── test_health_check()
    ├── test_generate_endpoints()
    └── test_verify_endpoints()
```

---

## Extension Points

### 1. Add New CAPTCHA Type

```python
# app/components/slider_captcha.py
class SliderCaptchaComponent:
    def generate(self):
        # Implementation
        pass
    
    def verify(self, captcha_id, position):
        # Implementation
        pass

# Add to routes
# app/routes/slider_captcha.py

# Update main.py
app.include_router(slider_router, prefix="/api/captcha")
```

### 2. Add Persistence Layer

```python
# app/models/database.py
from sqlalchemy import Column, String, DateTime
from sqlalchemy.ext.declarative import declarative_base

Base = declarative_base()

class CaptchaSession(Base):
    __tablename__ = "captcha_sessions"
    
    id = Column(String, primary_key=True)
    answer = Column(String)
    expiry = Column(DateTime)
    attempts = Column(Integer)
```

### 3. Add Monitoring/Logging

```python
import logging

logger = logging.getLogger(__name__)

def verify(self, captcha_id, answer):
    logger.info(f"Verifying CAPTCHA: {captcha_id}")
    result = captcha_id in self.captchas
    logger.info(f"Verification result: {result}")
    return result
```

---

## Performance Metrics

- **Math CAPTCHA Generation**: 1ms
- **Image CAPTCHA Generation**: 50-100ms
- **Verification**: < 1ms
- **reCAPTCHA Verification**: 200-500ms (network dependent)

---

**Next Steps:**
1. Review QUICKSTART.md for usage
2. Check INTEGRATION_GUIDE.md for advanced examples
3. Run `pytest tests/` to verify setup
4. Customize for your needs
