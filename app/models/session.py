from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, Text
from sqlalchemy.orm import relationship
from datetime import datetime
from app.models.base import Base

class Session(Base):
    
    __tablename__ = 'sessions'

    id = Column(Integer, primary_key=True, autoincrement=True)
    
    user_id = Column(Integer, ForeignKey('users.id', ondelete='CASCADE'), nullable=True)
    deck_id = Column(Integer, ForeignKey('decks.id', ondelete='CASCADE'), nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=True)
    
    # Relationships
    user = relationship("User", backref="sessions")
    deck = relationship("Deck", backref="sessions")
    card_reviews = relationship("CardReview", back_populates="session", cascade="all, delete-orphan")
    
    def __repr__(self):
        return f"<Session(id={self.id}, name='{self.name}', user_id={self.user_id}, deck_id={self.deck_id})>"
