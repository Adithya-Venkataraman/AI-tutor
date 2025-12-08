# client_save_wav.py
import requests, base64
from pathlib import Path

API_URL = "http://127.0.0.1:8000/voice-tutor"
IN_FILE = Path("sample.wav")
OUT_FILE = Path("out.wav")

with IN_FILE.open("rb") as f:
    r = requests.post(API_URL, files={"file": (IN_FILE.name, f, "audio/wav")})
    r.raise_for_status()
    data = r.json()

b64 = data.get("tts_audio_b64")
if not b64:
    print("No tts_audio_b64 in response; keys:", list(data.keys()))
else:
    OUT_FILE.write_bytes(base64.b64decode(b64))
    print("Saved", OUT_FILE.resolve())
