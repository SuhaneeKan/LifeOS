from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from backend.app.database.dependencies import get_db
from backend.app.schemas.task import TaskCreate, TaskUpdate, TaskResponse
from backend.app.services.task_service import TaskService

router = APIRouter(
    prefix="/tasks",
    tags=["Tasks"],
)


# ----------------------------
# Create
# ----------------------------

@router.post("/", response_model=TaskResponse)
def create_task(
    task: TaskCreate,
    db: Session = Depends(get_db),
):
    return TaskService.create_task(db, task)


# ----------------------------
# List All
# ----------------------------

@router.get("/", response_model=list[TaskResponse])
def get_tasks(db: Session = Depends(get_db)):
    return TaskService.get_tasks(db)


# ----------------------------
# Dashboard APIs
# ----------------------------

@router.get("/today", response_model=list[TaskResponse])
def get_today_tasks(db: Session = Depends(get_db)):
    return TaskService.get_today_tasks(db)


@router.get("/tomorrow", response_model=list[TaskResponse])
def get_tomorrow_tasks(db: Session = Depends(get_db)):
    return TaskService.get_tomorrow_tasks(db)


@router.get("/pending", response_model=list[TaskResponse])
def get_pending_tasks(db: Session = Depends(get_db)):
    return TaskService.get_pending_tasks(db)


# ----------------------------
# Single Task
# ----------------------------

@router.get("/{task_id}", response_model=TaskResponse)
def get_task(
    task_id: int,
    db: Session = Depends(get_db),
):
    return TaskService.get_task(db, task_id)


# ----------------------------
# Update
# ----------------------------

@router.patch("/{task_id}", response_model=TaskResponse)
def update_task(
    task_id: int,
    task: TaskUpdate,
    db: Session = Depends(get_db),
):
    return TaskService.update_task(db, task_id, task)


# ----------------------------
# Delete
# ----------------------------

@router.delete("/{task_id}")
def delete_task(
    task_id: int,
    db: Session = Depends(get_db),
):
    return TaskService.delete_task(db, task_id)