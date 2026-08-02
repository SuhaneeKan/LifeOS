from backend.app.schemas.task import TaskUpdate
from backend.app.services.task_service import TaskService
from backend.app.utils.date_parser import DateParser


class UpdateTaskHandler:

    @staticmethod
    def execute(task_id: int, data: dict, db):

        update_data = {}

        if data.get("title") is not None:
            update_data["title"] = data["title"]

        if data.get("description") is not None:
            update_data["description"] = data["description"]

        if data.get("priority") is not None:
            update_data["priority"] = data["priority"]

        if data.get("category") is not None:
            update_data["category"] = data["category"]

        if data.get("status") is not None:
            update_data["status"] = data["status"]

        if data.get("due_date") is not None:
            update_data["due_date"] = DateParser.parse_date(
                data["due_date"]
            )

        if data.get("due_time") is not None:
            update_data["due_time"] = DateParser.parse_time(
                data["due_time"]
            )

        if data.get("estimated_duration") is not None:
            update_data["estimated_duration"] = data["estimated_duration"]

        if data.get("reminder_before") is not None:
            update_data["reminder_before"] = data["reminder_before"]

        if data.get("recurrence") is not None:
            update_data["recurrence"] = data["recurrence"]

        if data.get("location") is not None:
            update_data["location"] = data["location"]

        if data.get("notes") is not None:
            update_data["notes"] = data["notes"]

        task = TaskUpdate(**update_data)

        return TaskService.update_task(
            db,
            task_id,
            task,
        )