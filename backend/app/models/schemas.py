from datetime import datetime
from typing import Optional

from pydantic import BaseModel


class TaskCreate(BaseModel):
    title: str
    description: Optional[str] = None
    priority: str = "Medium"
    category: str = "General"


class TaskResponse(BaseModel):
    id: int
    title: str
    description: Optional[str]
    priority: str
    category: str
    status: str
    completed: bool
    created_at: datetime

    model_config = {
        "from_attributes": True
    }