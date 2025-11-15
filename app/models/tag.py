from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, Text
from sqlalchemy.orm import relationship
from datetime import datetime
from app.models.user import Base

class Tag(Base):
    
    __tablename__ = 'tags'

    id = Column(Integer, primary_key=True, autoincrement=True)
    
    name = Column(Text, nullable=True)
