from fastapi import APIRouter

from backend.app.schemas.ai import TaskIntelligenceRequest
from backend.app.ai.life_engine.task_intelligence import TaskIntelligence

router = APIRouter(
    prefix="/ai",
    tags=["AI"],
)


@router.post("/update-task")
def update_task(request: TaskIntelligenceRequest):

    result = TaskIntelligence.understand(
        current_task=request.current_task,
        edited_task=request.edited_task,
    )

    return {
        "success": True,
        "data": result,
    }