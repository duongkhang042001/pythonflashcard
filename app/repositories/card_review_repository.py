from app.models.card_review import CardReview
from sqlalchemy.ext.asyncio import AsyncSession
from typing import List
from app.repositories.base_repository import BaseRepository

class CardReviewRepository(BaseRepository[CardReview]):
    def __init__(self, session: AsyncSession):
        super().__init__(session, model_class=CardReview)
