from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, Text
from sqlalchemy.orm import relationship
from datetime import datetime
from app.models.user import Base

class Deck(Base):
    
    __tablename__ = 'decks'

    id = Column(Integer, primary_key=True, autoincrement=True)
    
    user_id = Column(Integer, ForeignKey('users.id', ondelete='CASCADE'), nullable=True)
    
    name = Column(Text, nullable=False)
    
    description = Column(Text, nullable=True)
    
    link = Column(Text, nullable=True)
    
    style = Column(Integer, nullable=False)
    
    limit = Column(Integer, nullable=False)
    
    max_word = Column(Integer, nullable=False)
    
    created_at = Column(DateTime, default=datetime.utcnow, nullable=True)
    
    # Relationships
    user = relationship("User", backref="decks")
    cards = relationship("Card", backref="deck", cascade="all, delete-orphan")
    
    def __repr__(self):
        return f"<Deck(id={self.id}, name='{self.name}', user_id={self.user_id})>"
