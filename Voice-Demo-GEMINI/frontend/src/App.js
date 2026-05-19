import React, { useState, useRef } from "react";
import "./App.css";

function App() {
  const [isRecording, setIsRecording] = useState(false);
  const [transcript, setTranscript] = useState("");
  const [chatReply, setChatReply] = useState("");
  const recognitionRef = useRef(null);

  // Start browser speech recognition
  const startRecording = () => {
    const SpeechRecognition =
      window.SpeechRecognition || window.webkitSpeechRecognition;
    if (!SpeechRecognition) {
      alert("Speech Recognition not supported in this browser.");
      return;
    }
    const recognition = new SpeechRecognition();
    recognition.lang = "en-US";
    recognition.interimResults = false;
    recognition.maxAlternatives = 1;

    recognition.onresult = (event) => {
      const text = event.results[0][0].transcript;
      setTranscript(text);
      sendToGemini(text);
    };
    recognition.onerror = (event) => {
      alert("Speech recognition error: " + event.error);
      setIsRecording(false);
    };
    recognition.onend = () => {
      setIsRecording(false);
    };

    recognitionRef.current = recognition;
    recognition.start();
    setIsRecording(true);
  };

  const stopRecording = () => {
    if (recognitionRef.current) {
      recognitionRef.current.stop();
    }
    setIsRecording(false);
  };

  // Send transcript to Gemini backend
  const sendToGemini = async (text) => {
    try {
      const formData = new FormData();
      formData.append("text", text);
      const res = await fetch("http://localhost:8000/chat/", {
        method: "POST",
        body: formData,
      });
      const data = await res.json();
      setChatReply(data.reply);
      speakText(data.reply);
    } catch (err) {
      setChatReply("Error contacting server.");
    }
  };

  // Use browser TTS
  const speakText = (text) => {
    if ("speechSynthesis" in window) {
      const utterance = new window.SpeechSynthesisUtterance(text);
      utterance.lang = "en-US";
      window.speechSynthesis.speak(utterance);
    }
  };

  return (
    <div className="app">
      <div className="card">
        <div className="header">
          <div>
            <h1 className="title">Voice Chat — Gemini Style</h1>
            <div className="subtitle">Speak naturally and receive spoken responses.</div>
          </div>
          <div className="actions">
            <div className="small" aria-live="polite">
              Status: {isRecording ? (
                <span style={{ display: "inline-flex", alignItems: "center", gap: 8 }}>
                  <span className="recording-dot" aria-hidden="true" />
                  <span>Recording</span>
                </span>
              ) : (
                <span>Idle</span>
              )}
            </div>
          </div>
        </div>

        <div className="controls">
          <button className="btn" onClick={isRecording ? stopRecording : startRecording}>
            <svg className="micro-icon" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg" aria-hidden>
              <path d="M12 14a3 3 0 003-3V6a3 3 0 10-6 0v5a3 3 0 003 3z" fill="#fff" opacity=".98"/>
              <path d="M19 11a1 1 0 10-2 0 5 5 0 01-10 0 1 1 0 10-2 0 7 7 0 006 6.92V21h2v-3.08A7 7 0 0019 11z" fill="#fff" opacity=".9"/>
            </svg>
            {isRecording ? "Stop" : "Use Voice Mode"}
          </button>

          <button className="btn secondary" onClick={() => { setTranscript(""); setChatReply(""); }}>
            Clear
          </button>
        </div>

        <div className="panel-container">
          <div className="panel">
            <h3>Transcript</h3>
            <div className="content">{transcript || <span className="small">No transcript yet — click Use Voice Mode to begin.</span>}</div>
          </div>
          <div className="panel">
            <h3>Gemini Reply</h3>
            <div className="content">{chatReply || <span className="small">No reply yet.</span>}</div>
          </div>
        </div>

        <div className="footer">Built for clarity — responsive and accessible.</div>
      </div>
    </div>
  );
}

export default App;
