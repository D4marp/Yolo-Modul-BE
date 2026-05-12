from sqlalchemy import Column, Integer, String, Float, DateTime, Enum, func
from app.database import Base

class DetectionLog(Base):
    __tablename__ = "detection_logs"

    id           = Column(Integer, primary_key=True, index=True)
    source       = Column(Enum("web", "mobile"), nullable=False)
    person_count = Column(Integer, nullable=False, default=0)
    confidence   = Column(Float, nullable=True)
    frame_width  = Column(Integer, nullable=True)
    frame_height = Column(Integer, nullable=True)
    created_at   = Column(DateTime, server_default=func.now())
