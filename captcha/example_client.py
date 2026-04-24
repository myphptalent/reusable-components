"""
Example client for CAPTCHA Service
Demonstrates how to use the CAPTCHA service
"""

import asyncio
import aiohttp
import base64
from pathlib import Path


BASE_URL = "http://localhost:8000/api/captcha"


class CaptchaClient:
    """Simple CAPTCHA service client"""
    
    def __init__(self, base_url: str = BASE_URL):
        self.base_url = base_url
    
    async def generate_math_captcha(self, difficulty: str = "medium") -> dict:
        """Generate a math CAPTCHA"""
        async with aiohttp.ClientSession() as session:
            async with session.post(
                f"{self.base_url}/math/generate",
                json={"difficulty": difficulty},
            ) as response:
                return await response.json()
    
    async def verify_math_captcha(self, captcha_id: str, answer: int) -> dict:
        """Verify a math CAPTCHA"""
        async with aiohttp.ClientSession() as session:
            async with session.post(
                f"{self.base_url}/math/verify",
                json={"captcha_id": captcha_id, "answer": answer},
            ) as response:
                return await response.json()
    
    async def generate_image_captcha(
        self,
        size: int = 5,
        width: int = 250,
        height: int = 100,
    ) -> dict:
        """Generate an image CAPTCHA"""
        async with aiohttp.ClientSession() as session:
            async with session.post(
                f"{self.base_url}/image/generate",
                json={"size": size, "width": width, "height": height},
            ) as response:
                return await response.json()
    
    async def verify_image_captcha(self, captcha_id: str, answer: str) -> dict:
        """Verify an image CAPTCHA"""
        async with aiohttp.ClientSession() as session:
            async with session.post(
                f"{self.base_url}/image/verify",
                json={"captcha_id": captcha_id, "answer": answer},
            ) as response:
                return await response.json()
    
    async def save_image(self, image_base64: str, filename: str = "captcha.png"):
        """Save base64 image to file"""
        image_data = base64.b64decode(image_base64)
        with open(filename, "wb") as f:
            f.write(image_data)
        print(f"Image saved as {filename}")


async def example_math_captcha():
    """Example: Generate and verify math CAPTCHA"""
    print("\n=== Math CAPTCHA Example ===")
    client = CaptchaClient()
    
    # Generate CAPTCHA
    print("Generating math CAPTCHA...")
    result = await client.generate_math_captcha(difficulty="easy")
    print(f"Question: {result['question']}")
    print(f"CAPTCHA ID: {result['captcha_id']}")
    
    # Get user input
    try:
        answer = int(input("Enter your answer: "))
        
        # Verify CAPTCHA
        verification = await client.verify_math_captcha(result["captcha_id"], answer)
        print(f"Result: {verification['message']}")
        print(f"Valid: {verification['is_valid']}")
    except ValueError:
        print("Invalid input!")


async def example_image_captcha():
    """Example: Generate and verify image CAPTCHA"""
    print("\n=== Image CAPTCHA Example ===")
    client = CaptchaClient()
    
    # Generate CAPTCHA
    print("Generating image CAPTCHA...")
    result = await client.generate_image_captcha()
    print(f"CAPTCHA ID: {result['captcha_id']}")
    
    # Save image
    await client.save_image(result["image_base64"], "captcha_example.png")
    
    # Get user input
    answer = input("Enter the text from the image: ")
    
    # Verify CAPTCHA
    verification = await client.verify_image_captcha(result["captcha_id"], answer)
    print(f"Result: {verification['message']}")
    print(f"Valid: {verification['is_valid']}")


async def main():
    """Run examples"""
    print("CAPTCHA Service Client Examples")
    print("=" * 40)
    
    try:
        await example_math_captcha()
        await example_image_captcha()
    except Exception as e:
        print(f"Error: {e}")
        print("Make sure the CAPTCHA service is running on http://localhost:8000")


if __name__ == "__main__":
    asyncio.run(main())
