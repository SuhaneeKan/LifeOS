from sqlalchemy import Column, Integer, String, Boolean, DateTime, Date, Time
from sqlalchemy.sql import func

from backend.app.database.database import Base


class Task(Base):
    __tablename__ = "tasks"

    id = Column(Integer, primary_key=True, index=True)

    # Basic
    title = Column(String, nullable=False)
    description = Column(String, default="")

    # Classification
    priority = Column(String, default="Medium")
    category = Column(String, default="General")

    # Scheduling
    due_date = Column(Date, nullable=True)
    due_time = Column(Time, nullable=True)
    estimated_duration = Column(Integer, nullable=True)   # minutes
    reminder_before = Column(Integer, nullable=True)      # minutes
    recurrence = Column(String, nullable=True)

    # Context
    location = Column(String, nullable=True)
    notes = Column(String, nullable=True)

    # Progress
    status = Column(String, default="To Do")

    # Metadata
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now(),
    )