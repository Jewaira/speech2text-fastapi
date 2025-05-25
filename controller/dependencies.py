from services.transcribe import TranscribeService


async def get_transcribe_service()->TranscribeService:
    return TranscribeService()
