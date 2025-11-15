from typing import List
from app.models.deck import Deck
from app.models.user import User
from app.repositories.deck_repository import DeckRepository
from sqlalchemy.orm import selectinload


class DeckService:
    def __init__(self, deck_repository: DeckRepository):
        self.deck_repository = deck_repository

    async def get_all(self, user: User) -> List[Deck]:
        """Get all decks from the repository."""
        return await self.deck_repository.filter(user_id=user.id)

    async def create(self, user: User, name: str, description: str, link: str, style: int, limit: int, max_word: int) -> int:
        """Create a new deck."""
        deck_data = {
            "name": name,
            "description": description, 
            "link": link, 
            "style": style,
            "limit": limit,
            "max_word": max_word,
            "user_id": user.id
        }
        return await self.deck_repository.create(deck_data)

    async def update(self,id: int, user: User, name: str, description: str, link: str, style: int, limit: int, max_word: int) -> int:
        """Update deck by id."""
        deck_data = {
            "name": name,
            "description": description,
            "link": link, 
            "style": style,
            "limit": limit,
            "max_word": max_word,
            "user_id": user.id
        }
        return await self.deck_repository.update(id, deck_data)

    async def show(self, id: int) -> Deck:
        """Show detail deck by id."""
        return await self.deck_repository.get_by_id(id, load_options=[selectinload(Deck.cards)])

    async def delete(self, id: int) -> bool:
        """Delete deck by id."""
        return await self.deck_repository.delete(id)