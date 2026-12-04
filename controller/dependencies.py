from functools import lru_cache

from services.transcribe import TranscribeService


@lru_cache(maxsize=1)
def get_transcribe_service() -> TranscribeService:
    # Created once, so the model is loaded once instead of on every request
    return TranscribeService()
