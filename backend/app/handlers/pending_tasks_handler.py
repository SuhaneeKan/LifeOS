from backend.app.services.task_service import TaskService
from backend.app.utils.task_formatter import TaskFormatter


class PendingTasksHandler:

    @staticmethod
    def execute(data, db):

        tasks = TaskService.get_pending_tasks(db)

        return TaskFormatter.format(
            title="📌 Pending Tasks",
            intent="pending_tasks",
            tasks=tasks
        )