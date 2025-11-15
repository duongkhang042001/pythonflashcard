from app.repositories.card_review_repository import CardReviewRepository
from fastapi import HTTPException

class CardReviewService:
    def __init__(self, card_review_repository: CardReviewRepository):
        self.card_review_repository = card_review_repository

    async def updateLevel(self, id: int, level: str) -> int:
        """Update deck by id."""
        session_data = {
            "level": level,
            "is_correct": (level == "easy")
        }
        updated = await self.card_review_repository.update(id, session_data)
        if updated is None:
            raise HTTPException(status_code=404, detail="CardReview not found")
        return {"message": "CardReview updated"}