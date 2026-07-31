from datetime import date, time, datetime
from typing import Optional
from backend.app.core.constants import TaskStatus


from pydantic import BaseModel, ConfigDict


class TaskCreate(BaseModel):
    # Basic
    title: str
    description: str = ""

    # Classification
    priority: str = "Medium"
    category: str = "General"
    status: str = TaskStatus.TODO

    # Scheduling
    due_date: Optional[date] = None
    due_time: Optional[time] = None

    estimated_duration: Optional[int] = None
    reminder_before: Optional[int] = None

    recurrence: Optional[str] = None

    # Context
    location: Optional[str] = None
    notes: Optional[str] = None


class TaskUpdate(BaseModel):
    # Basic
    title: Optional[str] = None
    description: Optional[str] = None

    # Classification
    priority: Optional[str] = None
    category: Optional[str] = None

    # Scheduling
    due_date: Optional[date] = None
    due_time: Optional[time] = None

    estimated_duration: Optional[int] = None
    reminder_before: Optional[int] = None

    recurrence: Optional[str] = None

    # Context
    location: Optional[str] = None
    notes: Optional[str] = None

    # Progress
    status: Optional[str] = None
    


class TaskResponse(BaseModel):
    id: int

    # Basic
    title: str
    description: str

    # Classification
    priority: str
    category: str

    # Scheduling
    due_date: Optional[date] = None
    due_time: Optional[time] = None

    estimated_duration: Optional[int] = None
    reminder_before: Optional[int] = None

    recurrence: Optional[str] = None

    # Context
    location: Optional[str] = None
    notes: Optional[str] = None

    # Progress
    status: str


    # Metadata
    created_at: datetime
    updated_at: Optional[datetime] = None

    model_config = ConfigDict(from_attributes=True)