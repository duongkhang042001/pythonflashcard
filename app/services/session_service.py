from typing import List
from app.models.session import Session
from app.models.user import User
from app.repositories.session_repository import SessionRepository
from sqlalchemy.orm import selectinload
import random
from app.models.card_review import CardReview
from app.models.card import Card
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from datetime import datetime

class SessionService:
    def __init__(self, session_repository: SessionRepository):
        self.session_repository = session_repository

    async def create(self, user: User, deck_id: int) -> Session:
        """Tạo session và trả về CardReview đầu tiên (after_id=None) kèm Card."""
        session_data = {
            "user_id": user.id,
            "deck_id": deck_id
        }

        new_session = await self.session_repository.create(session_data)

        async with self.session_repository.session() as db:
            result = await db.execute(select(Card).where(Card.deck_id == deck_id))
            cards = result.scalars().all()

            random.shuffle(cards)

            card_reviews = []
            after_id = None

            for card in reversed(cards):
                review = CardReview(
                    session_id=new_session.id,
                    card_id=card.id,
                    is_correct=False,
                    next_review_date=datetime.utcnow(),
                    last_interval=None,
                    after_id=after_id
                )
                db.add(review)
                await db.flush()
                after_id = review.id
                card_reviews.append(review)

            await db.commit()
            return new_session

    async def show(self, id: int) -> Session:
        return await self.session_repository.get_card_review_by_id(id)
