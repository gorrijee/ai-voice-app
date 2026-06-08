from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import requests

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

ELEVENLABS_API_KEY = "sk_27b003315d2aa4c83b66651a7d028903eebf434cb5584952"
VOICE_ID = "21m00Tcm4TlvDq8ikWAM"  # default female voice

@app.get("/")
def home():
    return {"message": "AI Voice API Running"}

@app.get("/speak")
def speak(text: str):
    url = f"https://api.elevenlabs.io/v1/text-to-speech/{VOICE_ID}"

    headers = {
        "xi-api-key": ELEVENLABS_API_KEY,
        "Content-Type": "application/json"
    }

    data = {
        "text": text,
        "model_id": "eleven_monolingual_v1"
    }

    response = requests.post(url, json=data, headers=headers)

    audio_file = "output.mp3"
    with open(audio_file, "wb") as f:
        f.write(response.content)

    return {"status": "success", "audio": audio_file}

from fastapi.responses import FileResponse

@app.get("/download")
def download():
    return FileResponse("output.mp3", media_type="audio/mpeg", filename="voice.mp3")