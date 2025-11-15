from typing import List, Optional
from app.models.user import User
from app.repositories.user_repository import UserRepository


class UserService:
    def __init__(self, user_repository: UserRepository):
        self.user_repository = user_repository
    
    async def get_all_users(self) -> List[User]:
        """Get all users from the repository."""
        return await self.user_repository.get_all()
    
    async def get_user_by_id(self, user_id: int) -> Optional[User]:
        """Get a user by their ID."""
        return await self.user_repository.get_by_id(user_id)
        
    async def get_user_by_email(self, email: str) -> Optional[User]:
        """Get a user by their email."""
        users = await self.user_repository.filter(email=email)
        return users[0] if users else None
