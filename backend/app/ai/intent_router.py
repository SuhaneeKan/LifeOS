from backend.app.handlers.create_task_handler import CreateTaskHandler
from backend.app.handlers.today_summary_handler import TodaySummaryHandler
from backend.app.handlers.tomorrow_summary_handler import TomorrowSummaryHandler
from backend.app.handlers.pending_tasks_handler import PendingTasksHandler
from backend.app.handlers.list_tasks_handler import ListTasksHandler

class IntentRouter:

    handlers = {
    "create_task": CreateTaskHandler,
    #"update_task": UpdateTaskHandler,
    #"delete_task": DeleteTaskHandler,
    "list_tasks": ListTasksHandler,
    #general_chat": GeneralChatHandler
}

    @classmethod
    def execute(cls, data: dict, db):

        intent = data.get("intent")

        handler = cls.handlers.get(intent)

        if handler is None:
            return {
                "success": False,
                "intent": intent,
                "message": f"Unsupported intent: {intent}",
                "data": None,
            }

        return handler.execute(data, db)