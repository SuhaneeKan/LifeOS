from backend.app.services.task_service import TaskService
from backend.app.utils.task_formatter import TaskFormatter


class TodaySummaryHandler:

    @staticmethod
    def execute(data, db):

        tasks = TaskService.get_today_tasks(db)

        return TaskFormatter.format(
            title="📅 Today's Priorities",
            intent="today_summary",
            tasks=tasks
        )