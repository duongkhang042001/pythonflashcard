from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime
from app.models.card import Card
from app.schemas.card_schema import CardResponse

class SessionDetailResponse(BaseModel):
    id: int
    session_id: int
    card: CardResponse
    class Config:
        orm_mode = True

class SessionCreateResponse(BaseModel):
    id: int
    deck_id: int
    class Config:
        orm_mode = True

class CreateRequest(BaseModel):
    deck_id: int

class UpdateRequest(BaseModel):
    level: str
