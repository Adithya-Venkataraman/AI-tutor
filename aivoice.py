# aivoice.py
import base64
import io
import math
import struct
import wave
import os
import asyncio
from fastapi import FastAPI, UploadFile, File
from pydantic import BaseModel

# ====================================================
# FastAPI App
# ====================================================

app = FastAPI(title="Backend-Only Voice Tutor")

# Root route (so "/" doesn't give Not Found)
@app.get("/")
def root():
    return {
        "ok": True,
        "message": "Voice Tutor API is running. Use /voice-tutor or /docs"
    }

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")


# ====================================================
# Mock ASR (fake transcript based on audio duration)
# ====================================================
async def real_asr(audio_bytes: bytes) -> str:
    """
    Real transcription using OpenAI Whisper.
    """
    import openai
    from io import BytesIO

    openai.api_key = OPENAI_API_KEY

    # Whisper expects a file-like object
    audio_file = BytesIO(audio_bytes)
    audio_file.name = "audio.wav"  # Whisper requires name

    try:
        transcript = openai.Audio.transcribe(
            model="whisper-1",
            file=audio_file
        )
        return transcript["text"]
    except Exception as e:
        return f"(ASR error) {str(e)}"


async def ai_tutor_reply(prompt: str) -> str:
    """
    Real AI reply using GPT.
    """
    import openai
import utils.transport
import utils.session
    openai.api_key = OPENAI_API_KEY

    try:
        resp = openai.ChatCompletion.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": "You are a helpful tutor. Respond concisely."},
                {"role": "user", "content": prompt}
            ],
            max_tokens=200
        )
        return resp["choices"][0]["message"]["content"]
    except Exception as e:
        return f"(LLM error) {str(e)}"

# ====================================================
# Mock TTS (simple tone generator)
# ====================================================

SAMPLE_RATE = 22050

def generate_tone_wav(duration_s=0.8, freq=440.0) -> bytes:
    """Generate a small WAV tone (not real speech)."""
    buf = io.BytesIO()
    wav = wave.open(buf, "wb")
    wav.setnchannels(1)
    wav.setsampwidth(2)
    wav.setframerate(SAMPLE_RATE)

    num_samples = int(SAMPLE_RATE * duration_s)
    for i in range(num_samples):
        sample = 0.3 * math.sin(2 * math.pi * freq * i / SAMPLE_RATE)
        val = int(sample * 32767)
        wav.writeframes(struct.pack("<h", val))

    wav.close()
    return buf.getvalue()

async def mock_tts(text: str) -> bytes:
    freq = 220 + (len(text) % 200)
    return generate_tone_wav(freq=freq)


# ====================================================
# Response Model
# ====================================================

class TutorResponse(BaseModel):
    transcript: str
    ai_reply: str
    tts_audio_b64: str


# ====================================================
# Main Endpoint: POST /voice-tutor
# ====================================================

@app.post("/voice-tutor", response_model=TutorResponse)
async def voice_tutor(file: UploadFile = File(...)):
    """Accepts audio file → ASR → AI reply → TTS → returns JSON."""
    audio_bytes = await file.read()

    transcript = await real_asr(audio_bytes)
    ai_reply = await ai_tutor_reply(transcript)
    tts_bytes = await mock_tts(ai_reply)

    tts_b64 = base64.b64encode(tts_bytes).decode("ascii")

    return TutorResponse(
        transcript=transcript,
        ai_reply=ai_reply,
        tts_audio_b64=tts_b64
    )
