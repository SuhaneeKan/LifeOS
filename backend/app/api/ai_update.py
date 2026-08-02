from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from backend.app.database.dependencies import get_db
from backend.app.schemas.ai import TaskIntelligenceRequest
from backend.app.ai.life_engine.task_intelligence import TaskIntelligence
from backend.app.handlers.update_task import UpdateTaskHandler

router = APIRouter(
    prefix="/ai",
    tags=["AI"],
)


@router.post("/update-task")
def update_task(
    request: TaskIntelligenceRequest,
    db: Session = Depends(get_db),
):
    ai_result = TaskIntelligence.understand(
        current_task=request.current_task,
        edited_task=request.edited_task,
    )
    print("\n" + "=" * 60)
    print("AI RESULT")
    print(ai_result)
    print("=" * 60)

    updated_task = UpdateTaskHandler.execute(
        task_id=request.current_task["id"],
        data=ai_result,
        db=db,
    )

    return {
        "success": True,
        "data": updated_task,
    }