from app.models.session import Session
from sqlalchemy.ext.asyncio import AsyncSession
from typing import List
from app.repositories.base_repository import BaseRepository
from app.models.card_review import CardReview
from app.models.card import Card
from sqlalchemy import select
from sqlalchemy.orm import selectinload
from fastapi import HTTPException

class SessionRepository(BaseRepository[Session]):
    def __init__(self, session: AsyncSession):
        super().__init__(session, model_class=Session)

    async def get_db(self) -> AsyncSession:
        return await self.session_factory()
    
    async def get_card_review_by_id(self, id: int) -> CardReview:
        async with self.session() as db:
            query = (
                select(CardReview)
                .options(selectinload(CardReview.card))
                .where(CardReview.session_id == id)
                .where(CardReview.level.is_(None))
            )
            result = await db.execute(query)
            card_review = result.scalars().first()

        if not card_review:
            raise HTTPException(status_code=404, detail="CardReview not found")

        return card_review

