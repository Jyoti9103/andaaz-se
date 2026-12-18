from fastapi import FastAPI, UploadFile, File, HTTPException
from faster_whisper import WhisperModel
import os
import shutil

app = FastAPI(title="Andaaz Se")

UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)

whisper_model = None


@app.get("/")
def home():
    return {
        "message": "Welcome to Andaaz Se",
        "status": "Running"
    }


@app.get("/health")
def health():
    return {"status": "healthy"}


@app.post("/api/upload")
async def upload_audio(file: UploadFile = File(...)):
    file_path = os.path.join(UPLOAD_DIR, os.path.basename(file.filename))

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    return {
        "message": "Audio uploaded successfully!",
        "filename": os.path.basename(file.filename)
    }


@app.post("/api/transcribe/{filename}")
def transcribe_audio(filename: str):
    global whisper_model

    filename = os.path.basename(filename)
    file_path = os.path.join(UPLOAD_DIR, filename)

    if not os.path.exists(file_path):
        raise HTTPException(status_code=404, detail="Audio file not found")

    if whisper_model is None:
        whisper_model = WhisperModel(
            "base",
            device="cpu",
            compute_type="int8"
        )

    segments, info = whisper_model.transcribe(file_path)
    text = " ".join(segment.text for segment in segments)

    return {
        "filename": filename,
        "language": info.language,
        "transcription": text
    }