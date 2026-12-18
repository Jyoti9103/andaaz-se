from fastapi import APIRouter, HTTPException
from faster_whisper import WhisperModel
import os

router = APIRouter()

model = None


@router.post("/transcribe/{filename}")
def transcribe_audio(filename: str):

    global model

    if model is None:
        model = WhisperModel(
            "base",
            device="cpu",
            compute_type="int8"
        )

    filename = os.path.basename(filename)
    file_path = os.path.join("uploads", filename)

    if not os.path.exists(file_path):
        raise HTTPException(status_code=404, detail="Audio file not found")

    segments, info = model.transcribe(file_path)

    text = " ".join(segment.text for segment in segments)

    return {
        "filename": filename,
        "language": info.language,
        "transcription": text
    }
