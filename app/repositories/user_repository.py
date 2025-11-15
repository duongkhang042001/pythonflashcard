from typing import Optional
from app.models.user import User
from app.repositories.base_repository import BaseRepository
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

class UserRepository(BaseRepository[User]):
    def __init__(self, session: AsyncSession):
        super().__init__(session=session, model_class=User)

    async def get_user_by_email(self, email: str) -> Optional[User]:
        """Get a user by email address."""
        async with self.session() as db:
            result = await db.execute(
                select(self.model_class).where(self.model_class.email == email)
            )
            return result.scalars().first()

    async def get_user_by_username(self, username: str) -> Optional[User]:
        """Get a user by username."""
        async with self.session() as db:
            result = await db.execute(
                select(self.model_class).where(self.model_class.username == username)
            )
            return result.scalars().first()

    async def email_exists(self, email: str) -> bool:
        """Check if email already exists."""
        user = await self.get_user_by_email(email)
        return user is not None

    async def username_exists(self, username: str) -> bool:
        """Check if username already exists."""
        user = await self.get_user_by_username(username)
        return user is not None

    async def create_user(self, user_data: dict) -> User:
        """Create a new user with validation."""
        # Check if email already exists
        if await self.email_exists(user_data.get('email')):
            raise ValueError("Email already exists")

        # Check if username already exists
        if await self.username_exists(user_data.get('username')):
            raise ValueError("Username already exists")

        return await self.create(user_data)

    async def update_last_login(self, user_id: int) -> bool:
        """Update user's last login timestamp."""
        from datetime import datetime

        async with self.session() as db:
            result = await db.execute(
                select(self.model_class).where(self.model_class.id == user_id)
            )
            user = result.scalars().first()
            if user:
                user.last_login = datetime.utcnow()
                await db.commit()
                return True
            return False

    async def activate_user(self, user_id: int) -> bool:
        """Activate a user account."""
        async with self.session() as db:
            result = await db.execute(
                select(self.model_class).where(self.model_class.id == user_id)
            )
            user = result.scalars().first()
            if user:
                user.is_active = True
                await db.commit()
                return True
            return False

    async def deactivate_user(self, user_id: int) -> bool:
        """Deactivate a user account."""
        async with self.session() as db:
            result = await db.execute(
                select(self.model_class).where(self.model_class.id == user_id)
            )
            user = result.scalars().first()
            if user:
                user.is_active = False
                await db.commit()
                return True
            return False

    async def update_password(self, user_id: int, new_password_hash: str) -> bool:
        """Update user's password."""
        async with self.session() as db:
            result = await db.execute(
                select(self.model_class).where(self.model_class.id == user_id)
            )
            user = result.scalars().first()
            if user:
                user.password_hash = new_password_hash
                await db.commit()
                return True
            return False

    async def get_by_email(self, email: str):
        """Get a user by email."""
        async with self.session() as db:
            result = await db.execute(
                select(User).where(User.email == email)
            )
            return result.scalars().first()

    async def get_user_by_credentials(self, email: str, password_hash: str):
        """Get a user by email and password hash."""
        async with self.session() as db:
            result = await db.execute(
                select(User).where(User.email == email, User.password_hash == password_hash)
            )
            return result.scalars().first()