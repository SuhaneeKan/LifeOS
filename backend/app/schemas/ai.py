from typing import Any, Dict
from pydantic import BaseModel


class ChatRequest(BaseModel):
    message: str


class ChatResponse(BaseModel):
    response: Any


class TaskIntelligenceRequest(BaseModel):
    current_task: Dict[str, Any]
    edited_task: Dict[str, Any]