from typing import List, Optional
from app.models.card import Card
from app.models.user import User
from app.repositories.card_repository import CardRepository
from app.schemas.card_schema import CardCreate, CardUpdate


class CardService:
    def __init__(self, card_repository: CardRepository):
        self.card_repository = card_repository
    
    async def get_all_by_user_id(self, user: User) -> List[Card]:
        """Get all cards from the repository."""
        return await self.card_repository.get_all_by_user_id(user)
    
    async def get_by_id(self, card_id: int) -> Optional[Card]:
        """Get a card by ID."""
        return await self.card_repository.get_by_id(card_id)
    
    async def create(self, card_data: CardCreate) -> Card:
        """Create a new card."""
        card_dict = card_data.dict(exclude_unset=True)
        return await self.card_repository.create(card_dict)
    
    async def update(self, card_id: int, card_data: CardUpdate) -> Optional[Card]:
        """Update an existing card."""
        card_dict = card_data.dict(exclude_unset=True)
        return await self.card_repository.update(card_id, card_dict)
    
    async def delete(self, card_id: int) -> bool:
        """Delete a card by ID."""
        return await self.card_repository.delete(card_id)
    