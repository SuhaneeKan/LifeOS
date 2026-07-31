from backend.app.schemas.task import TaskCreate
from backend.app.services.task_service import TaskService
from backend.app.utils.date_parser import DateParser


class CreateTaskHandler:

    @staticmethod
    def execute(data: dict, db):

        # Parse natural language date & time
        due_date = DateParser.parse_date(data.get("due_date"))
        due_time = DateParser.parse_time(data.get("due_time"))

        task = TaskCreate(
            title=data.get("title"),
            description=data.get("description") or "",
            priority=data.get("priority", "Medium"),
            category=data.get("category", "General"),

            due_date=due_date,
            due_time=due_time,

            estimated_duration=data.get("estimated_duration"),
            reminder_before=data.get("reminder_before"),

            recurrence=data.get("recurrence"),

            location=data.get("location"),
            notes=data.get("notes"),
        )

        created_task = TaskService.create_task(db, task)

        return {
            "success": True,
            "intent": "create_task",
            "message": "Task created successfully.",
            "data": {
                "id": created_task.id,
                "title": created_task.title,
                "description": created_task.description,
                "priority": created_task.priority,
                "category": created_task.category,

                "due_date": str(created_task.due_date) if created_task.due_date else None,
                "due_time": str(created_task.due_time) if created_task.due_time else None,

                "estimated_duration": created_task.estimated_duration,
                "reminder_before": created_task.reminder_before,
                "recurrence": created_task.recurrence,

                "location": created_task.location,
                "notes": created_task.notes,

                "status": created_task.status,
                "completed": created_task.completed,

                "created_at": str(created_task.created_at),
                "updated_at": str(created_task.updated_at) if created_task.updated_at else None,
            },
        }