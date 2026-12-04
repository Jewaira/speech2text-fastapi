import asyncio
import os
import tempfile
from functools import lru_cache

from schema.response import ResponseDto

MODEL_NAME = os.getenv("ASR_MODEL", "stt_hi_conformer_ctc_medium")


@lru_cache(maxsize=1)
def load_asr_model():
    """Load the NeMo model once per process and reuse it for every request."""
    import nemo.collections.asr as nemo_asr

    return nemo_asr.models.ASRModel.from_pretrained(model_name=MODEL_NAME)


class TranscribeService:
    def __init__(self, asr_model=None):
        self.asr_model = asr_model if asr_model is not None else load_asr_model()

    def _transcribe_file(self, audio_path: str) -> str:
        result = self.asr_model.transcribe([audio_path])[0]
        # Newer NeMo versions return Hypothesis objects, older ones plain strings
        return getattr(result, "text", result)

    async def audio_transcribe(self, audio_bytes: bytes) -> ResponseDto:
        # A unique temp file per request, always removed afterwards
        with tempfile.NamedTemporaryFile(suffix=".wav", delete=False) as tmp:
            tmp.write(audio_bytes)
            path = tmp.name
        try:
            # NeMo is blocking, so run it off the event loop
            text = await asyncio.to_thread(self._transcribe_file, path)
        finally:
            os.remove(path)
        return ResponseDto(text=text)
