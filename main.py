from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import HTMLResponse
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
VOICE_ID = "21m00Tcm4TlvDq8ikWAM"


# 🌐 FRONTEND (YOUR WEBSITE)
@app.get("/", response_class=HTMLResponse)
def home():
    return """
    <!DOCTYPE html>
    <html>
    <head>
        <title>AI Voice Generator</title>
        <style>
            body {
                font-family: Arial;
                text-align: center;
                margin-top: 50px;
                background: #f4f4f4;
            }

            textarea {
                width: 60%;
                height: 120px;
                font-size: 16px;
            }

            button {
                padding: 10px 20px;
                font-size: 16px;
                margin-top: 10px;
                cursor: pointer;
            }

            #status {
                margin-top: 20px;
            }
        </style>
    </head>

    <body>

    <h1>AI Voice Generator 🚀</h1>

    <textarea id="text" placeholder="Type something..."></textarea>
    <br>

    <button onclick="generateVoice()">Generate Voice</button>
    <button onclick="downloadAudio()">Download MP3</button>

    <p id="status"></p>

    <script>
    async function generateVoice() {
        let text = document.getElementById("text").value;

        document.getElementById("status").innerText = "Generating...";

        let res = await fetch(`/speak?text=${text}`);
        let data = await res.json();

        document.getElementById("status").innerText =
            "Done! File: " + data.audio;
    }

    function downloadAudio() {
        window.open("/download");
    }
    </script>

    </body>
    </html>
    """


# 🎤 TEXT TO SPEECH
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


# 📥 DOWNLOAD
@app.get("/download")
def download():
    return FileResponse("output.mp3", media_type="audio/mpeg", filename="voice.mp3")