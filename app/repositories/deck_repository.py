from app.models.deck import Deck
from sqlalchemy.ext.asyncio import AsyncSession
from typing import List
from app.repositories.base_repository import BaseRepository

class DeckRepository(BaseRepository[Deck]):
    def __init__(self, session: AsyncSession):
        super().__init__(session, model_class=Deck)
