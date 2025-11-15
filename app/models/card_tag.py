from sqlalchemy import Column, Integer, ForeignKey, Text
from sqlalchemy.orm import relationship
from app.models.user import Base

class CardTag(Base):
    
    __tablename__ = 'card_tags'

    id = Column(Integer, primary_key=True, autoincrement=True)
    
    card_id = Column(Integer, ForeignKey('cards.id', ondelete='CASCADE'), nullable=True)
    
    tag_id = Column(Integer, ForeignKey('tags.id', ondelete='CASCADE'), nullable=True)
    
    def __repr__(self):
        return f"<CardTag(id={self.id}, card_id={self.card_id}, tag='{self.tag}')>"
