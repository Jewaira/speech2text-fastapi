# Hindi Speech-to-Text API

[![CI](https://github.com/Jewaira/speech2text-fastapi/actions/workflows/ci.yml/badge.svg)](https://github.com/Jewaira/speech2text-fastapi/actions/workflows/ci.yml)
![Python](https://img.shields.io/badge/python-3.11%2B-blue)
![Model](https://img.shields.io/badge/model-NVIDIA%20NeMo%20Conformer--CTC-76b900)

**Send a 5–10 second Hindi voice clip, get the text back: a FastAPI service around NVIDIA's NeMo Conformer-CTC model, packaged in Docker.**

---

## How it works

```mermaid
flowchart LR
    C[Client] -->|POST /transcribe<br/>.wav file| V{Checks}
    V -->|not .wav, unreadable,<br/>or not 5-10 s| E[400 with a clear reason]
    V -->|ok| T[Temp file]
    T --> M[NeMo Conformer-CTC<br/>loaded once at first request]
    M --> R["{ text: ... }"]
```

- **The model loads once** and is reused for every request, instead of being reloaded per call.
- **Inference runs in a worker thread**, so the server keeps answering other requests while NeMo works.
- **Each request gets its own temp file**, which is always deleted, even if transcription fails.
- **Validation gives useful errors**: wrong file type, unreadable audio, or a clip outside 5–10 seconds each return a 400 that says exactly what's wrong.

## Run it in 3 commands

```bash
git clone https://github.com/Jewaira/speech2text-fastapi.git && cd speech2text-fastapi
docker build -t speech2text .
docker run -p 8000:8000 speech2text     # API docs at http://localhost:8000/docs
```

The first request downloads the model, so it takes a little longer.

Try it:

```bash
curl -F "file=@hindi_clip.wav" http://localhost:8000/transcribe
# {"text": "..."}
```

## API

| Method | Endpoint | Input | Output |
| --- | --- | --- | --- |
| POST | `/transcribe` | `.wav` file, 5–10 seconds, mono, 16 kHz recommended | `{"text": "..."}` |
| GET | `/health` | | `{"status": "ok"}` |

## Tests

```bash
pip install -r requirements-dev.txt
pytest -q
```

The tests swap the NeMo model for a fake one, so they run in seconds without a GPU or the heavy torch and NeMo install. They cover valid clips, wrong durations, wrong file types, unreadable audio, temp-file cleanup, and that each file is transcribed exactly once.

## Project layout

```
app.py                     FastAPI app
controller/transcribe.py   POST /transcribe and input validation
controller/dependencies.py one shared TranscribeService
services/transcribe.py     model loading and transcription
schema/response.py         response model
tests/                     API tests with a fake model
```

## Tech stack

FastAPI · NVIDIA NeMo (`stt_hi_conformer_ctc_medium`) · PyTorch · soundfile · Docker · pytest · GitHub Actions

More detail on design choices: [Description.md](Description.md)
