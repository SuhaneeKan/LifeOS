from fastapi import HTTPException
from sqlalchemy.orm import Session

from backend.app.models.task import Task
from backend.app.schemas.task import TaskCreate, TaskUpdate


class TaskService:

    @staticmethod
    def create_task(db: Session, task: TaskCreate):
        db_task = Task(
            title=task.title,
            description=task.description,
            priority=task.priority,
            category=task.category,
        )

        db.add(db_task)
        db.commit()
        db.refresh(db_task)

        return db_task

    @staticmethod
    def get_tasks(db: Session):
        return db.query(Task).all()

    @staticmethod
    def get_task(db: Session, task_id: int):
        task = db.query(Task).filter(Task.id == task_id).first()

        if not task:
            raise HTTPException(status_code=404, detail="Task not found")

        return task

    @staticmethod
    def update_task(db: Session, task_id: int, task_data: TaskUpdate):
        task = db.query(Task).filter(Task.id == task_id).first()

        if not task:
            raise HTTPException(status_code=404, detail="Task not found")

        updates = task_data.model_dump(exclude_unset=True)

        for key, value in updates.items():
            setattr(task, key, value)

        db.commit()
        db.refresh(task)

        return task

    @staticmethod
    def delete_task(db: Session, task_id: int):
        task = db.query(Task).filter(Task.id == task_id).first()

        if not task:
            raise HTTPException(status_code=404, detail="Task not found")

        db.delete(task)
        db.commit()

        return {"message": "Task deleted successfully"}