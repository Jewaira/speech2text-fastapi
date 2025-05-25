import asyncio
from concurrent.futures import ThreadPoolExecutor
from fastapi import HTTPException, status
import nemo.collections.asr as nemo_asr
from schema.response import ResponseDto
import time
import os


class TranscribeService():
    def __init__(self):
        self.asr_model= nemo_asr.models.ASRModel.from_pretrained(model_name="stt_hi_conformer_ctc_medium")
    
    async def save_temp_file(self, file):
        temp_file_name = str(time.time())
        with open(temp_file_name + ".wav", "wb") as temp_file:  
            content = await file.read()  # Await the coroutine
            temp_file.write(content) 
        return temp_file_name + ".wav"

    async def delete_temp_file(self,file_path):
        try:
            os.remove(file_path)
            return True
        except: 
            return False
    
    async def atranscribe(self, audio_path: str) -> str:
        with ThreadPoolExecutor() as executor:
            loop = asyncio.get_event_loop()
            transcription = await loop.run_in_executor(
                executor, 
                lambda: self.asr_model.transcribe([audio_path])[0].text  
            )
            return transcription

    async def audio_transcribe(self,file):
        file_path=await self.save_temp_file(file)
        transcript= self.asr_model.transcribe([file_path])[0].text
        transcript=await self.atranscribe(file_path)
        file_deleted=await self.delete_temp_file(file_path)
        if file_deleted:
            return ResponseDto(
                text=transcript
            )
        else:
            raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, 
            detail="something went wrong"
        )

    
