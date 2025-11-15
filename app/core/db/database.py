from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from contextlib import asynccontextmanager

class DatabaseSessionManager:
    def __init__(self, db_url: str, environment: str):
        # Convert SQL Alchemy URL to async format if needed
        if db_url.startswith('postgresql:'):
            db_url = db_url.replace('postgresql:', 'postgresql+asyncpg:')
        
        self.engine = create_async_engine(
            db_url,
            echo=(environment.lower() != "production"),
            pool_pre_ping=True,  
            pool_size=10,  
            max_overflow=20  
        )
        self.SessionLocal = sessionmaker(
            autocommit=False, 
            autoflush=False, 
            bind=self.engine, 
            class_=AsyncSession
        )
        self.Base = declarative_base()

    @asynccontextmanager
    async def session(self) -> AsyncSession: # type: ignore
        db = self.SessionLocal()
        try:
            yield db
        finally:
            await db.close()
