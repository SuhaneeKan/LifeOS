from datetime import datetime

from sqlalchemy import Boolean, Column, DateTime, Integer, String

from backend.app.database.database import Base


class Task(Base):
    __tablename__ = "tasks"

    id = Column(Integer, primary_key=True, index=True)

    title = Column(String, nullable=False)
    description = Column(String, nullable=True)

    priority = Column(String, default="Medium")
    category = Column(String, default="General")
    status = Column(String, default="Pending")

    completed = Column(Boolean, default=False)

    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)