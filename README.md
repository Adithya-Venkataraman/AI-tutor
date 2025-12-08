# 🧠🎙️ AI Voice Tutor — FastAPI Backend
A lightweight backend for real-time voice tutoring with speech recognition, AI reasoning, and audio responses.



## ⭐ Overview
This project implements a **backend-only voice tutoring system** using **FastAPI**.  
It supports:

- 🎤 Upload any audio file (WAV/MP3/M4A/MP4 video audio)  
- 📝 Real speech-to-text transcription (OpenAI Whisper)  
- 🤖 Genuine AI responses using GPT  
- 🔊 Audio replies (simple tone-based TTS, upgradeable to real TTS)  
- 🧪 Full API testing interface via `/docs`  
- 🎯 Ready for upgrades (streaming, roleplay, microphone input, real TTS)

This serves as a foundational engine for a **voice tutor**, language-learning assistant, or conversational AI backend.


## 🚀 Features

### ✔ Speech-to-Text (Whisper ASR)
- Real transcription using **OpenAI Whisper**
- Supports: `.wav`, `.mp3`, `.m4a`, `.aac`, `.mp4`, `.mkv`
- Handles speech, songs, lectures, or movie audio

### ✔ AI Tutor Replies (GPT)
- Powered by **GPT models**
- Helpful, concise tutoring-style replies  
- Persona behavior customizable via system prompts  

### ✔ Audio Response (TTS)
- Mock tone-based TTS (upgradeable easily)
- Returns audio encoded as base64  
- Optional direct WAV output endpoint  

### ✔ Developer Friendly
- Clean modular functions (ASR, GPT, TTS separated)
- Works via cURL, Python scripts, or `/docs` UI  
- Supports future features like roleplay, streaming audio, and conversation loops



## 🗂️ Project Structure
Ai-tutor/
│

-├── aivoice.py # FastAPI backend with Whisper + GPT support

-├── client_save_wav.py # Example Python client (decode + save TTS audio)

-├── sample.wav # Test audio file

-└── README.md # Documentation



## 🛠️ Installation & Setup

### 1️⃣ Clone the Repository

git clone https://github.com/Lazer609/Ai-tutor.git

cd Ai-tutor

2️⃣ Create & Activate Virtual Environment
python -m venv .venv
# Windows PowerShell
 .\ .venv\Scripts\Activate.ps1
# macOS / Linux
source .venv/bin/activate

3️⃣ Install Dependencies
pip install fastapi "uvicorn[standard]" python-multipart openai

🔑 Environment Variables

Set your OpenAI key:

PowerShell:
$env:OPENAI_API_KEY="sk-xxxx"

macOS / Linux:
export OPENAI_API_KEY="sk-xxxx"

▶️ Running the Server
uvicorn aivoice:app --reload


Visit the interactive API:

http://127.0.0.1:8000/docs

🎤 Using the API
Endpoint: POST /voice-tutor

Uploads an audio file → returns:

transcript

AI tutor reply

TTS audio (base64)

Example (PowerShell or CMD):

curl.exe -X POST "http://127.0.0.1:8000/voice-tutor" -F "file=@sample.wav" -o resp.json

## 🎧 Decoding the Audio Reply
$json = Get-Content .\resp.json | ConvertFrom-Json
[IO.File]::WriteAllBytes("out.wav",[Convert]::FromBase64String($json.tts_audio_b64))
start out.wav

## 📦 Sample API Response
{
  "transcript": "Hello, this is a real audio test.",
  "ai_reply": "Great job! Your pronunciation is clear. Try slowing down for clarity.",
  "tts_audio_b64": "UklGRkY..."
}

## 🎥 Uploading Movie Files

You can upload .mp4, .mkv, .mov files.

Whisper transcribes the audio track if the file is within the ~25MB API limit.

For larger movies:

Extract audio with ffmpeg

Split into chunks, or

Use local Whisper (no size limits)

🧩 Roadmap / Future Enhancements
## Short Term

Add /voice-tutor/wav for direct WAV output

Add real TTS (ElevenLabs or OpenAI TTS)

Add roleplay personas (doctor, teacher, interviewer, etc.)

## Medium Term

Continuous conversation loop

Real-time streaming (WebSockets / WebRTC)

Microphone-based frontend

## Long Term

Full UI with audio waveforms

Multi-language tutor modes

Automatic video/audio chunking for long files


