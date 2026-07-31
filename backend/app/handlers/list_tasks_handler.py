from backend.app.services.task_service import TaskService
from backend.app.utils.task_formatter import TaskFormatter


class ListTasksHandler:

    @staticmethod
    def execute(data, db):

        filter_type = data.get("filter")

        if filter_type == "today":
            tasks = TaskService.get_today_tasks(db)
            title = "📅 Today's Priorities"

        elif filter_type == "tomorrow":
            tasks = TaskService.get_tomorrow_tasks(db)
            title = "📅 Tomorrow's Agenda"

        elif filter_type == "pending":
            tasks = TaskService.get_pending_tasks(db)
            title = "📌 Pending Tasks"

        else:
            return {
                "success": False,
                "message": f"Unknown filter: {filter_type}"
            }

        return TaskFormatter.format(
            title=title,
            intent="list_tasks",
            tasks=tasks
        )