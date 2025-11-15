from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, Text
from sqlalchemy.orm import relationship
from datetime import datetime
from app.models.user import Base

class Card(Base):
    
    __tablename__ = 'cards'

    id = Column(Integer, primary_key=True, autoincrement=True)
    
    deck_id = Column(Integer, ForeignKey('decks.id', ondelete='CASCADE'), nullable=True)
    
    title = Column(Text, nullable=False)
    
    title_back = Column(Text, nullable=True)
    
    type = Column(Text, nullable=True)
    
    type_back = Column(Text, nullable=True)
    
    ipa = Column(Text, nullable=True)
    
    group_name = Column(Text, nullable=True)
    
    meaning = Column(Text, nullable=True)
    
    meaning_back = Column(Text, nullable=True)
    
    example = Column(Text, nullable=True)
    
    hint = Column(Text, nullable=True)
    
    image_url = Column(Text, nullable=True)
    
    created_at = Column(DateTime, default=datetime.utcnow, nullable=True)
    
    learned_at = Column(DateTime, nullable=True)
    
    reminder_at = Column(DateTime, nullable=True)
    
    # Relationships
    reviews = relationship("CardReview", back_populates="card")
    tags = relationship("CardTag", backref="card", cascade="all, delete-orphan")
    
    def __repr__(self):
        return f"<Card(id={self.id}, title='{self.title}', deck_id={self.deck_id})>"
