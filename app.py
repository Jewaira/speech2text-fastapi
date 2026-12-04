from fastapi import FastAPI

from controller import api_router

app = FastAPI(title="Hindi Speech-to-Text")
app.include_router(api_router)


@app.get("/health")
async def health():
    return {"status": "ok"}
