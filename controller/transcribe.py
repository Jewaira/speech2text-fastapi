import io

import soundfile as sf
from fastapi import APIRouter, Depends, HTTPException, UploadFile, status

from controller.dependencies import get_transcribe_service
from schema.response import ResponseDto
from services.transcribe import TranscribeService

router = APIRouter()

MIN_SECONDS = 5
MAX_SECONDS = 10


def audio_duration(contents: bytes) -> float:
    """Duration in seconds, or 400 if the bytes aren't a readable audio file."""
    try:
        info = sf.info(io.BytesIO(contents))
    except Exception:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid audio file: could not read it as WAV",
        )
    return info.frames / info.samplerate


@router.post("", response_model=ResponseDto)
async def transcribe(
    file: UploadFile,
    transcribe_service: TranscribeService = Depends(get_transcribe_service),
):
    if not file.filename or not file.filename.lower().endswith(".wav"):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Only .wav files are supported",
        )

    contents = await file.read()
    duration = audio_duration(contents)

    if not MIN_SECONDS <= duration <= MAX_SECONDS:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=(
                f"Audio duration must be between {MIN_SECONDS} and {MAX_SECONDS} seconds. "
                f"Current duration: {duration:.2f} seconds"
            ),
        )

    return await transcribe_service.audio_transcribe(contents)
