from pydantic import BaseModel

class ResponseDto(BaseModel):
    text: str