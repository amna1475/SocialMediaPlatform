from sqlalchemy import Column, Integer, String, Text, DateTime
from sqlalchemy.sql import func
from app.database import Base

class Advertisement(Base):
    __tablename__ = "advertisements"
    
    ad_id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    title = Column(String(255), nullable=False)
    media = Column(String(255), nullable=True)
    target_audience = Column(Text, nullable=True)  # JSON string or comma-separated values
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    is_active = Column(Integer, default=1)  # 1 = active, 0 = inactive

