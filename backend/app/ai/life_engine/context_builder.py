from datetime import datetime


class ContextBuilder:

    @staticmethod
    def build(
        current_task: dict,
        edited_task: dict,
    ) -> dict:

        return {
            "today": datetime.now().strftime("%Y-%m-%d"),
            "current_task": current_task,
            "edited_task": edited_task,
            "timezone": "Asia/Kolkata"
        }