from app.models.tag import Tag
from sqlalchemy.ext.asyncio import AsyncSession
from app.repositories.base_repository import BaseRepository

class TagRepository(BaseRepository[Tag]):
    def __init__(self, session: AsyncSession):
        super().__init__(session, model_class=Tag)

