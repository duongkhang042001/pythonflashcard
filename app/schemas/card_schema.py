from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class CardResponse(BaseModel):
    id: int
    deck_id: Optional[int]
    title: str
    title_back: Optional[str]
    type: Optional[str]
    type_back: Optional[str]
    ipa: Optional[str]
    group_name: Optional[str]
    meaning: Optional[str]
    meaning_back: Optional[str]
    example: Optional[str]
    hint: Optional[str]
    image_url: Optional[str]
    created_at: Optional[datetime]
    learned_at: Optional[datetime]
    reminder_at: Optional[datetime]

    class Config:
        orm_mode = True

class CardCreate(BaseModel):
    deck_id: Optional[int]
    title: str
    title_back: Optional[str] = None
    type: Optional[str] = None
    type_back: Optional[str] = None
    ipa: Optional[str] = None
    group_name: Optional[str] = None
    meaning: Optional[str] = None
    meaning_back: Optional[str] = None
    example: Optional[str] = None
    hint: Optional[str] = None
    image_url: Optional[str] = None

class CardUpdate(BaseModel):
    deck_id: Optional[int] = None
    title: Optional[str] = None
    title_back: Optional[str] = None
    type: Optional[str] = None
    type_back: Optional[str] = None
    ipa: Optional[str] = None
    group_name: Optional[str] = None
    meaning: Optional[str] = None
    meaning_back: Optional[str] = None
    example: Optional[str] = None
    hint: Optional[str] = None
    image_url: Optional[str] = None
