from backend.app.services.task_service import TaskService
from backend.app.utils.task_formatter import TaskFormatter


class TomorrowSummaryHandler:

    @staticmethod
    def execute(data, db):

        tasks = TaskService.get_tomorrow_tasks(db)

        return TaskFormatter.format(
            title="📅 Tomorrow's Agenda",
            intent="tomorrow_summary",
            tasks=tasks
        )