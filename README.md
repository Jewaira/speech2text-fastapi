
# FastAPI Transcription Service

A FastAPI service for audio transcription.

## Prerequisites
- Docker installed
- (Optional) Python 3.8+ if running locally

## Running with Docker

1. **Build the container**:
   ```bash
   docker build -t transcription-service .
   ```

2. **Run the container**:
   ```bash
   docker run -d -p 8000:8000 --name transcription-app transcription-service
   ```

3. **Access the API**:
   - Docs: http://localhost:8000/docs
   - Redoc: http://localhost:8000/redoc

## Environment Variables
Configure via `-e` flag in `docker run` or an `.env` file:
- `MODEL_SIZE` - Whisper model size (default: `base`)
- `DEVICE` - `cuda` or `cpu` (default: `cpu`)

## Development
To run locally without Docker:
```bash
python -m pip install -r requirements.txt
uvicorn app.main:app --reload
