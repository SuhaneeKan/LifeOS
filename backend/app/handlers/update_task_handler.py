from backend.app.schemas.task import TaskUpdate
from backend.app.services.task_service import TaskService
from backend.app.utils.date_parser import DateParser


class UpdateTaskHandler:

    @staticmethod
    def execute(task_id: int, data: dict, db):

        due_date = DateParser.parse_date(data.get("due_date"))
        due_time = DateParser.parse_time(data.get("due_time"))

        task = TaskUpdate(
            title=data.get("title"),
            description=data.get("description"),
            priority=data.get("priority"),
            category=data.get("category"),

            due_date=due_date,
            due_time=due_time,

            estimated_duration=data.get("estimated_duration"),
            reminder_before=data.get("reminder_before"),

            recurrence=data.get("recurrence"),

            location=data.get("location"),
            notes=data.get("notes"),

            status=data.get("status"),
        )

        updated_task = TaskService.update_task(
            db,
            task_id,
            task,
        )

        return {
            "success": True,
            "intent": "update_task",
            "message": "Task updated successfully.",
            "data": updated_task,
        }