# Voice Mode Chat (Gemini API)

This project demonstrates a full-stack implementation of a "Use voice mode" feature using FastAPI (Python) for the backend and React for the frontend, powered by Gemini API for chat and (optionally) voice features.

## Features
- Record voice and transcribe to text (speech-to-text, Gemini API)
- Convert text response to audio (text-to-speech, Gemini API)
- Live voice chat experience with Gemini chat completion

## Getting Started

### Backend (FastAPI)
1. Navigate to `backend` folder:
   ```bash
   cd backend
   ```
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Add your Gemini API key to `.env`:
   ```env
   GEMINI_API_KEY=your-gemini-api-key-here
   ```
4. Run the server:
   ```bash
   uvicorn main:app --reload
   ```

### Frontend (React)
1. Navigate to `frontend` folder:
   ```bash
   cd frontend
   ```
2. Install dependencies:
   ```bash
   npm install
   ```
3. Start the React app:
   ```bash
   npm start
   ```

## Usage
- Open the React app in your browser (usually at http://localhost:3000)
- Click "Use Voice Mode" to record your voice
- The backend will transcribe and respond with audio using Gemini API

## Note
- The backend currently uses placeholders for Gemini speech-to-text and TTS. Integrate with Gemini's APIs for production use.
