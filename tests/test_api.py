import io
import os

import numpy as np
import pytest
import soundfile as sf
from fastapi.testclient import TestClient

from app import app
from controller.dependencies import get_transcribe_service
from services.transcribe import TranscribeService


class FakeModel:
    """Stands in for the NeMo model and records every call."""

    def __init__(self):
        self.calls = []

    def transcribe(self, paths):
        self.calls.append(paths[0])
        assert os.path.exists(paths[0])
        return ["नमस्ते दुनिया"]


@pytest.fixture
def model():
    return FakeModel()


@pytest.fixture
def client(model):
    app.dependency_overrides[get_transcribe_service] = lambda: TranscribeService(asr_model=model)
    yield TestClient(app)
    app.dependency_overrides.clear()


def wav_bytes(seconds, rate=16000):
    buf = io.BytesIO()
    sf.write(buf, np.zeros(int(seconds * rate), dtype="float32"), rate, format="WAV")
    return buf.getvalue()


def post(client, name, data):
    return client.post("/transcribe", files={"file": (name, data, "audio/wav")})


def test_valid_audio_is_transcribed_once(client, model):
    response = post(client, "clip.wav", wav_bytes(7))
    assert response.status_code == 200
    assert response.json() == {"text": "नमस्ते दुनिया"}
    assert len(model.calls) == 1


def test_temp_file_is_removed(client, model):
    post(client, "clip.wav", wav_bytes(7))
    assert not os.path.exists(model.calls[0])


@pytest.mark.parametrize("seconds", [2, 12])
def test_wrong_duration_gives_clear_message(client, model, seconds):
    response = post(client, "clip.wav", wav_bytes(seconds))
    assert response.status_code == 400
    detail = response.json()["detail"]
    assert detail.startswith("Audio duration must be between 5 and 10 seconds")
    assert model.calls == []


def test_non_wav_name_is_rejected(client):
    assert post(client, "clip.mp3", wav_bytes(7)).status_code == 400


def test_garbage_wav_is_rejected(client):
    response = post(client, "clip.wav", b"not audio")
    assert response.status_code == 400
    assert "Invalid audio file" in response.json()["detail"]


def test_health(client):
    assert client.get("/health").json() == {"status": "ok"}
