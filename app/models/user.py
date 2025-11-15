from sqlalchemy import Column, Integer, String, Boolean, DateTime
from datetime import datetime
from app.models.base import Base

class User(Base):
    
    __tablename__ = 'users'

    id = Column(Integer, primary_key=True, autoincrement=True)
    
    email = Column(String(255), unique=True, nullable=False)
    
    name = Column(String(100), nullable=True)
    
    password_hash = Column(String(255), nullable=True)
    
    provider = Column(String(50), nullable=True)
    
    provider_user_id = Column(String(255), nullable=True)
    
    avatar_url = Column(String(500), nullable=True)
    
    is_active = Column(Boolean, default=True, nullable=False)
    
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)
    
    @property
    def username(self):
        return self.name
    
    def __repr__(self):
        return f"<User(id={self.id}, email='{self.email}', name='{self.name}')>"
