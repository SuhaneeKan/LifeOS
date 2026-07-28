from fastapi import APIRouter

from backend.app.schemas.ai import ChatRequest, ChatResponse
from backend.app.services.ai_service import AIService

router = APIRouter(
    prefix="/ai",
    tags=["AI"],
)


@router.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest):
    response = AIService.chat(request.message)
    return ChatResponse(response=response)