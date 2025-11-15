from typing import TypeVar, Generic, List, Optional, Type, Any, Sequence
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, delete, update, desc
from sqlalchemy.sql import Select
from sqlalchemy.orm import selectinload
import asyncio

ModelType = TypeVar("ModelType")


class BaseRepository(Generic[ModelType]):
    """Base repository class with common CRUD operations."""
    
    def __init__(self, session: AsyncSession, model_class: Type[ModelType]):
        self.session = session
        self.model_class = model_class
    
    async def get_by_id(self, id: int, load_options: Optional[Sequence] = None) -> Optional[ModelType]:
        """Get a record by ID."""
        async with self.session() as db:
            stmt: Select = select(self.model_class).where(self.model_class.id == id)

            if load_options:
                stmt = stmt.options(*load_options)

            result = await db.execute(stmt)
            return result.scalars().first()
    
    async def get_all(self) -> List[ModelType]:
        """Get all records."""
        async with self.session() as db:
            result = await db.execute(
                select(self.model_class).order_by(desc(self.model_class.id))
            )
        return result.scalars().all()

    
    async def filter(self, **filters) -> List[ModelType]:
        """Filter records based on given filters."""
        async with self.session() as db:
            query = select(self.model_class).options(selectinload(self.model_class.cards))
            for key, value in filters.items():
                if hasattr(self.model_class, key):
                    query = query.where(getattr(self.model_class, key) == value)
            query = query.order_by(desc(self.model_class.id))
            result = await db.execute(query)
            return result.scalars().all()
    
    async def create(self, obj_in: dict) -> ModelType:
        """Create a new record."""
        async with self.session() as db:
            db_obj = self.model_class(**obj_in)
            db.add(db_obj)
            await db.commit()
            await db.refresh(db_obj)
            return db_obj
    
    async def update(self, id: int, obj_in: dict) -> Optional[ModelType]:
        """Update a record."""
        async with self.session() as db:
            result = await db.execute(
                select(self.model_class).where(self.model_class.id == id)
            )
            db_obj = result.scalars().first()
            if db_obj:
                for key, value in obj_in.items():
                    if hasattr(db_obj, key):
                        setattr(db_obj, key, value)
                await db.commit()
                await db.refresh(db_obj)
            return db_obj
    
    async def delete(self, id: int) -> bool:
        """Delete a record by ID."""
        async with self.session() as db:
            result = await db.execute(
                select(self.model_class).where(self.model_class.id == id)
            )
            db_obj = result.scalars().first()
            if db_obj:
                await db.delete(db_obj)
                await db.commit()
                return True
            return False