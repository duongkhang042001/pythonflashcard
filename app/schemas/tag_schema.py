from pydantic import BaseModel
from typing import Optional

class TagResponse(BaseModel):
    id: int
    name: str

    class Config:
        orm_mode = True

class TagCreateRequest(BaseModel):
    name: str

class TagUpdateRequest(BaseModel):
    name: str

class ErrorResponse(BaseModel):
    detail: str
    error_code: Optional[str] = None

class TagNotFoundError(Exception):
    pass