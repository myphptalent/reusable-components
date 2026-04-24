#!/usr/bin/env python3
"""
Generate Solution Document for CAPTCHA Service Project
Creates a comprehensive Word document with technology stack and API details
"""

from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH

def add_heading(doc, text, level=1):
    """Add a heading to the document"""
    doc.add_heading(text, level=level)

def add_paragraph(doc, text, bold=False, italic=False):
    """Add a paragraph with optional formatting"""
    p = doc.add_paragraph(text)
    if bold or italic:
        for run in p.runs:
            if bold:
                run.bold = True
            if italic:
                run.italic = True
    return p

def create_solution_document():
    """Create the solution document"""
    doc = Document()
    
    # Title
    title = doc.add_heading('CAPTCHA Service Solution Document', 0)
    title_format = title.paragraph_format
    title_format.alignment = WD_ALIGN_PARAGRAPH.CENTER
    
    # Add date and version
    doc.add_paragraph('Version 1.0.0 | Date: February 2026').alignment = WD_ALIGN_PARAGRAPH.CENTER
    doc.add_paragraph('')
    
    # ==================== TABLE OF CONTENTS ====================
    doc.add_heading('Table of Contents', 1)
    toc_items = [
        '1. Project Overview',
        '2. Technology Stack',
        '3. System Architecture',
        '4. API Documentation',
        '5. Setup & Installation',
        '6. Deployment Guide'
    ]
    for item in toc_items:
        doc.add_paragraph(item, style='List Bullet')
    doc.add_page_break()
    
    # ==================== PROJECT OVERVIEW ====================
    doc.add_heading('1. Project Overview', 1)
    doc.add_paragraph(
        'The CAPTCHA Service is a reusable, production-ready component built with FastAPI '
        'that provides three types of CAPTCHA verification mechanisms: Math-based challenges, '
        'Image-based CAPTCHA, and Google reCAPTCHA integration. The service includes a modern '
        'React frontend for testing all CAPTCHA types.'
    )
    
    doc.add_heading('Key Features', 2)
    features = [
        'Three CAPTCHA types (Math, Image, reCAPTCHA)',
        'RESTful API with automatic OpenAPI documentation',
        'Reusable components for easy integration',
        'React frontend with Vite for testing',
        'Full test coverage with pytest',
        'Production-ready error handling and validation',
        'CORS support for cross-origin requests',
        'Environment-based configuration'
    ]
    for feature in features:
        doc.add_paragraph(feature, style='List Bullet')
    doc.add_page_break()
    
    # ==================== TECHNOLOGY STACK ====================
    doc.add_heading('2. Technology Stack', 1)
    
    # Backend
    doc.add_heading('Backend Technologies', 2)
    backend_table = doc.add_table(rows=1, cols=2)
    backend_table.style = 'Light Grid Accent 1'
    header_cells = backend_table.rows[0].cells
    header_cells[0].text = 'Component'
    header_cells[1].text = 'Technology / Version'
    
    backend_data = [
        ('Framework', 'FastAPI 0.104.1'),
        ('ASGI Server', 'Uvicorn 0.24.0'),
        ('Data Validation', 'Pydantic 2.12.4'),
        ('Configuration', 'Pydantic Settings 2.12.0'),
        ('Image Generation', 'Pillow (PIL) 10.1.0'),
        ('Async HTTP', 'aiohttp 3.9.1'),
        ('Environment Mgmt', 'python-dotenv 1.0.0'),
        ('Testing Framework', 'pytest 7.4.3 + pytest-asyncio'),
        ('Python Version', '3.10+'),
    ]
    
    for component, tech in backend_data:
        row = backend_table.add_row()
        row.cells[0].text = component
        row.cells[1].text = tech
    
    doc.add_paragraph('')
    
    # Frontend
    doc.add_heading('Frontend Technologies', 2)
    frontend_table = doc.add_table(rows=1, cols=2)
    frontend_table.style = 'Light Grid Accent 1'
    header_cells = frontend_table.rows[0].cells
    header_cells[0].text = 'Component'
    header_cells[1].text = 'Technology / Version'
    
    frontend_data = [
        ('Framework', 'React 18.2.0'),
        ('Build Tool', 'Vite 5.4.21'),
        ('Routing', 'React Router v6 6.30.3'),
        ('HTTP Client', 'Fetch API (native)'),
        ('Package Manager', 'npm'),
        ('Styling', 'CSS3'),
        ('Node.js Version', '14.0+'),
    ]
    
    for component, tech in frontend_data:
        row = frontend_table.add_row()
        row.cells[0].text = component
        row.cells[1].text = tech
    
    doc.add_page_break()
    
    # ==================== SYSTEM ARCHITECTURE ====================
    doc.add_heading('3. System Architecture', 1)
    
    doc.add_heading('High-Level Architecture', 2)
    doc.add_paragraph(
        'The project consists of two main parts:'
    )
    
    arch_items = [
        ('Backend API (Python/FastAPI)', 
         'Provides CAPTCHA generation and verification endpoints. Includes three reusable components for Math, Image, and reCAPTCHA challenges.'),
        ('Frontend (React/Vite)', 
         'User interface for testing all CAPTCHA types. Communicates with backend via HTTP REST API.'),
    ]
    
    for title, desc in arch_items:
        p = doc.add_paragraph(style='List Bullet')
        p.add_run(title).bold = True
        p.add_run(f': {desc}')
    
    doc.add_heading('Project Structure', 2)
    structure = '''
Backend (app/)
├── components/        # Reusable CAPTCHA logic
│   ├── math_captcha.py
│   ├── image_captcha.py
│   └── recaptcha.py
├── routes/           # API endpoints
├── models/           # Pydantic data models
├── config/           # Settings & configuration
└── main.py           # FastAPI application

Frontend (frontend/src/)
├── pages/            # React pages (Math, Image, reCAPTCHA)
├── components/       # Reusable components (Nav)
├── api.js            # API helper functions
└── App.jsx           # Main React component
    '''
    doc.add_paragraph(structure, style='List Number')
    
    doc.add_page_break()
    
    # ==================== API DOCUMENTATION ====================
    doc.add_heading('4. API Documentation', 1)
    
    doc.add_heading('Base URL', 2)
    doc.add_paragraph('http://localhost:8001/api/captcha')
    
    # Health Check
    doc.add_heading('Health Check Endpoint', 2)
    doc.add_paragraph('GET /health', style='List Bullet')
    doc.add_paragraph('Returns service status.')
    
    p = doc.add_paragraph()
    p.add_run('Response:\n').bold = True
    doc.add_paragraph('{ "status": "healthy", "service": "captcha-service", "version": "1.0.0" }', 
                     style='List Bullet')
    
    doc.add_paragraph('')
    
    # ==================== MATH CAPTCHA ====================
    doc.add_heading('Math CAPTCHA API', 2)
    
    doc.add_heading('Generate Math CAPTCHA', 3)
    doc.add_paragraph('POST /math/generate')
    
    p = doc.add_paragraph()
    p.add_run('Request Body:\n').bold = True
    doc.add_paragraph('{"difficulty": "easy|medium|hard"}', style='List Bullet')
    
    p = doc.add_paragraph()
    p.add_run('Response:\n').bold = True
    resp = '''
{
  "captcha_id": "uuid-string",
  "question": "What is 45 + 23?",
  "status": "success",
  "message": "Math CAPTCHA generated successfully"
}'''
    doc.add_paragraph(resp, style='List Bullet')
    
    doc.add_heading('Verify Math CAPTCHA', 3)
    doc.add_paragraph('POST /math/verify')
    
    p = doc.add_paragraph()
    p.add_run('Request Body:\n').bold = True
    doc.add_paragraph('{"captcha_id": "uuid-string", "answer": 68}', style='List Bullet')
    
    p = doc.add_paragraph()
    p.add_run('Response:\n').bold = True
    resp = '''
{
  "status": "success",
  "message": "CAPTCHA verified successfully",
  "is_valid": true
}'''
    doc.add_paragraph(resp, style='List Bullet')
    
    doc.add_page_break()
    
    # ==================== IMAGE CAPTCHA ====================
    doc.add_heading('Image CAPTCHA API', 2)
    
    doc.add_heading('Generate Image CAPTCHA', 3)
    doc.add_paragraph('POST /image/generate')
    
    p = doc.add_paragraph()
    p.add_run('Request Body:\n').bold = True
    doc.add_paragraph('{"size": 5, "width": 250, "height": 100}', style='List Bullet')
    
    p = doc.add_paragraph()
    p.add_run('Response:\n').bold = True
    resp = '''
{
  "captcha_id": "uuid-string",
  "image_base64": "iVBORw0KGgoAAAANSUhEUgAAA...",
  "status": "success",
  "message": "Image CAPTCHA generated successfully"
}'''
    doc.add_paragraph(resp, style='List Bullet')
    
    doc.add_heading('Verify Image CAPTCHA', 3)
    doc.add_paragraph('POST /image/verify')
    
    p = doc.add_paragraph()
    p.add_run('Request Body:\n').bold = True
    doc.add_paragraph('{"captcha_id": "uuid-string", "answer": "ABC123"}', style='List Bullet')
    
    p = doc.add_paragraph()
    p.add_run('Response:\n').bold = True
    resp = '''
{
  "status": "success",
  "message": "CAPTCHA verified successfully",
  "is_valid": true
}'''
    doc.add_paragraph(resp, style='List Bullet')
    
    doc.add_page_break()
    
    # ==================== RECAPTCHA ====================
    doc.add_heading('Google reCAPTCHA API', 2)
    
    doc.add_heading('Verify reCAPTCHA Token', 3)
    doc.add_paragraph('POST /recaptcha/verify')
    
    p = doc.add_paragraph()
    p.add_run('Request Body:\n').bold = True
    doc.add_paragraph('{"token": "reCAPTCHA_token_from_frontend"}', style='List Bullet')
    
    p = doc.add_paragraph()
    p.add_run('Response:\n').bold = True
    resp = '''
{
  "status": "success",
  "message": "reCAPTCHA verified successfully",
  "is_valid": true,
  "score": 0.9
}'''
    doc.add_paragraph(resp, style='List Bullet')
    
    doc.add_page_break()
    
    # ==================== API WORKFLOW ====================
    doc.add_heading('API Workflow', 2)
    
    doc.add_heading('Math CAPTCHA Flow', 3)
    flow_steps = [
        'Client calls POST /math/generate with difficulty level',
        'Server generates random arithmetic problem and returns captcha_id + question',
        'User solves the problem and submits answer',
        'Client calls POST /math/verify with captcha_id and answer',
        'Server validates answer and returns is_valid status',
        'If valid, CAPTCHA record is deleted (prevents reuse)',
    ]
    for i, step in enumerate(flow_steps, 1):
        doc.add_paragraph(f'{i}. {step}', style='List Number')
    
    doc.add_heading('Image CAPTCHA Flow', 3)
    flow_steps = [
        'Client calls POST /image/generate with optional size/dimensions',
        'Server generates random text, renders PIL image with noise, returns captcha_id + image_base64',
        'Client displays image to user',
        'User enters text they see and submits',
        'Client calls POST /image/verify with captcha_id and answer',
        'Server validates (case-insensitive) and returns is_valid status',
    ]
    for i, step in enumerate(flow_steps, 1):
        doc.add_paragraph(f'{i}. {step}', style='List Number')
    
    doc.add_heading('reCAPTCHA Flow', 3)
    flow_steps = [
        'Frontend loads Google reCAPTCHA script with SITE_KEY',
        'User interacts with reCAPTCHA widget (v3 executes automatically)',
        'Google returns a token to frontend',
        'Client calls POST /recaptcha/verify with token',
        'Server sends token to Google servers for verification',
        'Google returns success/failure and score (v3)',
        'Server returns is_valid and optional score to client',
    ]
    for i, step in enumerate(flow_steps, 1):
        doc.add_paragraph(f'{i}. {step}', style='List Number')
    
    doc.add_page_break()
    
    # ==================== SETUP & INSTALLATION ====================
    doc.add_heading('5. Setup & Installation', 1)
    
    doc.add_heading('Backend Setup', 2)
    steps = [
        'Clone or navigate to the project directory',
        'Create virtual environment: python -m venv venv',
        'Activate: source venv/bin/activate (Linux/Mac) or venv\\Scripts\\activate (Windows)',
        'Install dependencies: pip install -r requirements.txt',
        'Copy .env.example to .env and configure settings',
        'Start server: python -m uvicorn app.main:app --reload',
        'Access API: http://localhost:8001/docs',
    ]
    for i, step in enumerate(steps, 1):
        doc.add_paragraph(f'{i}. {step}', style='List Number')
    
    doc.add_heading('Frontend Setup', 2)
    steps = [
        'Navigate to frontend folder: cd frontend',
        'Install dependencies: npm install',
        'Copy .env.example to .env and set VITE_API_BASE',
        'Start dev server: CHOKIDAR_USEPOLLING=true npm run dev',
        'Open http://localhost:5173 in browser',
    ]
    for i, step in enumerate(steps, 1):
        doc.add_paragraph(f'{i}. {step}', style='List Number')
    
    doc.add_page_break()
    
    # ==================== SECURITY FEATURES ====================
    doc.add_heading('Security Features', 2)
    security = [
        'Input validation: All requests validated with Pydantic',
        'Session expiration: CAPTCHAs expire after configured timeout',
        'Attempt limiting: Max 3 verification attempts per CAPTCHA',
        'CORS support: Configurable cross-origin requests',
        'Error handling: No sensitive information in error messages',
        'Async verification: reCAPTCHA uses async HTTP with timeouts',
    ]
    for feature in security:
        doc.add_paragraph(feature, style='List Bullet')
    
    # ==================== DEPLOYMENT ====================
    doc.add_heading('6. Deployment Guide', 1)
    
    doc.add_heading('Docker Deployment', 2)
    doc.add_paragraph(
        'The backend can be containerized with Docker for production deployment.'
    )
    commands = [
        'Build: docker build -t captcha-service .',
        'Run: docker run -p 8001:8001 captcha-service',
    ]
    for cmd in commands:
        doc.add_paragraph(cmd, style='List Bullet')
    
    doc.add_heading('Cloud Deployment Options', 2)
    platforms = [
        'AWS Lambda (serverless)',
        'Google Cloud Run',
        'Heroku',
        'DigitalOcean',
        'Azure App Service',
    ]
    for platform in platforms:
        doc.add_paragraph(platform, style='List Bullet')
    
    doc.add_heading('Production Checklist', 2)
    checklist = [
        'Set DEBUG=false in .env',
        'Use HTTPS for all endpoints',
        'Implement rate limiting on endpoints',
        'Add monitoring and logging',
        'Store CAPTCHA sessions in Redis/database',
        'Configure CORS for specific domains',
        'Set up automated backups',
        'Implement CI/CD pipeline',
    ]
    for item in checklist:
        doc.add_paragraph(item, style='List Bullet')
    
    doc.add_page_break()
    
    # ==================== CONCLUSION ====================
    doc.add_heading('Conclusion', 1)
    doc.add_paragraph(
        'The CAPTCHA Service is a comprehensive, production-ready solution for integrating '
        'CAPTCHA verification into any FastAPI application. With three flexible CAPTCHA types, '
        'clear API documentation, and a complete React frontend, it provides a turnkey solution '
        'for protecting against automated attacks and spam.'
    )
    
    doc.add_paragraph('')
    doc.add_paragraph('For more information, see the project README.md and API documentation at /docs endpoint.')
    
    return doc

if __name__ == '__main__':
    doc = create_solution_document()
    output_path = 'CAPTCHA_Solution_Document.docx'
    doc.save(output_path)
    print(f'✅ Solution document created: {output_path}')
