"""
Quick start script for CAPTCHA service
Run this to start the CAPTCHA service
"""

import os
import sys
import subprocess
from pathlib import Path


def setup_environment():
    """Setup Python environment"""
    print("Setting up environment...")
    
    # Check if .env exists
    env_file = Path(".env")
    if not env_file.exists():
        print("Creating .env from .env.example...")
        env_example = Path(".env.example")
        if env_example.exists():
            env_file.write_text(env_example.read_text())
            print("✓ .env created")
        else:
            print("⚠ .env.example not found")
    else:
        print("✓ .env already exists")


def install_dependencies():
    """Install dependencies"""
    print("\nInstalling dependencies...")
    result = subprocess.run(
        [sys.executable, "-m", "pip", "install", "-r", "requirements.txt"],
        capture_output=True,
        text=True,
    )
    
    if result.returncode == 0:
        print("✓ Dependencies installed")
    else:
        print("✗ Failed to install dependencies")
        print(result.stderr)
        return False
    
    return True


def run_server():
    """Run the FastAPI server"""
    print("\nStarting CAPTCHA Service...")
    print("Server will be available at: http://localhost:8000")
    print("API Docs: http://localhost:8000/docs")
    print("Press Ctrl+C to stop\n")
    
    try:
        subprocess.run([
            sys.executable,
            "-m",
            "uvicorn",
            "app.main:app",
            "--reload",
            "--host",
            "0.0.0.0",
            "--port",
            "8000",
        ])
    except KeyboardInterrupt:
        print("\n\nServer stopped.")


def main():
    """Main entry point"""
    print("=" * 50)
    print("FastAPI CAPTCHA Service - Quick Start")
    print("=" * 50)
    
    setup_environment()
    
    if not install_dependencies():
        sys.exit(1)
    
    run_server()


if __name__ == "__main__":
    main()
