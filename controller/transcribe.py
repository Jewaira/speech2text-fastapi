from fastapi import APIRouter, UploadFile, HTTPException, status, Depends
from pydantic import BaseModel
from controller.dependencies import get_transcribe_service
from schema.response import ResponseDto
from services.transcribe import TranscribeService
import io
import librosa
import numpy as np

router = APIRouter()

@router.post('', response_model=ResponseDto)
async def transcribe(file: UploadFile, transcribe_service: TranscribeService = Depends(get_transcribe_service)):
    if not file.filename or not file.filename.lower().endswith('.wav'):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST, 
            detail="Only .wav files are supported"
        )
 
    contents = await file.read()
    
    try:
        audio_data, sample_rate = librosa.load(io.BytesIO(contents), sr=None)
        duration_seconds = len(audio_data) / sample_rate
        
        if duration_seconds < 5 or duration_seconds > 10:
            raise HTTPException(
                status_code=400,
                detail=f"Audio duration must be between 5 and 10 seconds. Current duration: {duration_seconds:.2f} seconds"
            )
            
        
    except Exception as e:
        raise HTTPException(
            status_code=400,
            detail=f"Invalid audio file: {str(e)}"
        )

    await file.seek(0)
    
    return await transcribe_service.audio_transcribe(file)