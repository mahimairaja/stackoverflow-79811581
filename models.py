from sqlalchemy import Column, DateTime, ForeignKey, Integer, String, Text, func
from sqlalchemy.orm import relationship

from database import Base


class Session(Base):
    __tablename__ = "sessions"
    id = Column(Integer, primary_key=True)
    title = Column(String(255))
    transcript = Column(Text)
    summary = Column(Text)
    created_at = Column(DateTime, default=func.now())
    questions = relationship("Question", back_populates="session")


class Question(Base):
    __tablename__ = "questions"
    id = Column(Integer, primary_key=True)
    session_id = Column(Integer, ForeignKey("sessions.id"))
    prompt = Column(Text)
    qtype = Column(String(50))
    created_at = Column(DateTime, default=func.now())
    session = relationship("Session", back_populates="questions")
