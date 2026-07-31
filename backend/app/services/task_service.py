
from datetime import date, timedelta, time

from fastapi import HTTPException
from sqlalchemy.orm import Session

from backend.app.models.task import Task
from backend.app.schemas.task import TaskCreate, TaskUpdate
from backend.app.core.constants import TaskStatus


class TaskService:

    @staticmethod
    def create_task(db: Session, task: TaskCreate):
        db_task = Task(
            # Basic
            title=task.title,
            description=task.description,
            status=task.status,

            # Classification
            priority=task.priority,
            category=task.category,

            # Scheduling
            due_date=task.due_date,
            due_time=task.due_time,
            estimated_duration=task.estimated_duration,
            reminder_before=task.reminder_before,
            recurrence=task.recurrence,

            # Context
            location=task.location,
            notes=task.notes,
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
    @staticmethod
    def sort_tasks(tasks):

        priority_order = {
            "High": 0,
            "Medium": 1,
            "Low": 2
        }

        tasks.sort(
            key=lambda task: (
                priority_order.get(task.priority, 3),
                task.due_time or time.max
            )
        )

        return tasks

    @staticmethod
    def get_today_tasks(db: Session):

        today = date.today()

        tasks = (
            db.query(Task)
           .filter(
                Task.due_date == today,
                Task.status.in_([
                    TaskStatus.TODO,
                    TaskStatus.DOING
                ])
            )
            .all()
        )

        return TaskService.sort_tasks(tasks)

    @staticmethod
    def get_tomorrow_tasks(db: Session):

        tomorrow = date.today() + timedelta(days=1)

        tasks = (
            db.query(Task)
        .filter(
            Task.due_date == tomorrow,
            Task.status.in_([
                TaskStatus.TODO,
                TaskStatus.DOING
            ])
        )
            .all()
        )

        return TaskService.sort_tasks(tasks)
    @staticmethod
    def get_pending_tasks(db: Session):

        tasks = (
            db.query(Task)
            .filter(
                Task.status.in_([
                    TaskStatus.TODO,
                    TaskStatus.DOING
                ])
            )
            .all()
        )

        return TaskService.sort_tasks(tasks)