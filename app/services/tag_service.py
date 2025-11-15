from typing import List
from app.models.tag import Tag
from app.repositories.tag_repository import TagRepository


class TagService:
    def __init__(self, tag_repository: TagRepository):
        self.tag_repository = tag_repository

    # API Lấy danh sách Tag
    async def get_all(self) -> List[Tag]:
        """Get all tags from the repository."""
        return await self.tag_repository.get_all()

    # API Tạo Tag
    async def create(self, name: str) -> int:
        """Create a new tag."""
        tag_data = {
            "name": name,
        }
        return await self.tag_repository.create(tag_data)

    # API Sửa Tag
    async def update(self, id: int, name: str) -> int:
        """Update tag by id."""
        tag_data = {
            "name": name,
        }
        return await self.tag_repository.update(id, tag_data)

    # API Xoá Tag
    async def delete(self, id: int) -> bool:
        """Delete tag by id."""
        return await self.tag_repository.delete(id)