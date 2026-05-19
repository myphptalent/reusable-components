import os
import os
from fastapi import FastAPI, Form
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv
import google.generativeai as genai

load_dotenv()
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
genai.configure(api_key=GEMINI_API_KEY)

app = FastAPI()

# Allow CORS for frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.post("/chat/")
async def chat(text: str = Form(...)):
    # Gemini chat completion
    model = genai.GenerativeModel("gemini-2.5-flash")
    response = model.generate_content(text)
    reply = response.text
    return {"reply": reply}

@app.get("/")
def root():
    return {"message": "Voice Chat API (Gemini) is running."}
