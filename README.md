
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


