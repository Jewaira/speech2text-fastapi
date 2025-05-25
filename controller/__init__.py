from fastapi import APIRouter
from .transcribe import router

api_router=APIRouter()

api_router.include_router(router,prefix='/transcribe')