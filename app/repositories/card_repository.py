from app.models.card import Card
from sqlalchemy.ext.asyncio import AsyncSession
from typing import List
from app.models.user import User
from app.models.deck import Deck
from sqlalchemy import select
from app.repositories.base_repository import BaseRepository

class CardRepository(BaseRepository[Card]):
    def __init__(self, session: AsyncSession):
        super().__init__(session, model_class=Card)

    async def get_all_by_user_id(self, user: User) -> List[Card]:
        async with self.session() as db:
            query = (
                select(Card)
                .join(Deck, Card.deck_id == Deck.id)
                .where(Deck.user_id == user.id)
            )
            result = await db.execute(query)
            return result.scalars().all()
