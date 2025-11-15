from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime
from app.models.card import Card
from app.schemas.card_schema import CardResponse

class DeckResponse(BaseModel):
    id: int
    name: str
    description: str
    link: Optional[str]
    style: Optional[int]
    limit: Optional[int]
    max_word: Optional[int]
    card_count: int
    created_at: Optional[datetime]

    class Config:
        orm_mode = True

class DeckDetailResponse(BaseModel):
    id: int
    name: str
    description: str
    link: Optional[str]
    style: Optional[int]
    limit: Optional[int]
    max_word: Optional[int]
    created_at: Optional[datetime]
    cards: List[CardResponse]

    class Config:
        orm_mode = True

class CreateRequest(BaseModel):
    name: str
    description: str
    link: str
    style: int
    limit: int
    max_word: int

    class Config:
        orm_mode = True

class UpdateRequest(BaseModel):
    name: str
    description: str
    link: str
    style: int
    limit: int
    max_word: int

    class Config:
        orm_mode = True

class IDResponse(BaseModel):
    id: int