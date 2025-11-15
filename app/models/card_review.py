from sqlalchemy import Column, Integer, DateTime, ForeignKey, Text, Boolean, Interval, CheckConstraint
from sqlalchemy.orm import relationship
from datetime import datetime
from app.models.base import Base

class CardReview(Base):

    __tablename__ = 'card_reviews'

    id = Column(Integer, primary_key=True, autoincrement=True)
    
    session_id = Column(Integer, ForeignKey('sessions.id', ondelete='CASCADE'), nullable=True)
    
    card_id = Column(Integer, ForeignKey('cards.id', ondelete='CASCADE'), nullable=True)
    
    review_date = Column(DateTime, default=datetime.utcnow, nullable=True)

    is_correct = Column(Boolean, nullable=False)

    level = Column(Text, nullable=False)

    next_review_date = Column(DateTime, nullable=False)

    last_interval = Column(Interval, nullable=True)

    after_id = Column(Integer, ForeignKey('card_reviews.id', ondelete='SET NULL'), nullable=True)

    # Relationships (string-based để tránh lỗi import vòng)
    session = relationship("Session", back_populates="card_reviews")
    card = relationship("Card", back_populates="reviews")
    after = relationship("CardReview", remote_side=[id], backref="before")

    def __repr__(self):
        return f"<CardReview(id={self.id}, card_id={self.card_id}, session_id={self.session_id})>"