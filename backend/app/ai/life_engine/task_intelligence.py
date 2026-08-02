import json

from backend.app.ai.client import AIClient
from backend.app.ai.parser import AIParser
from backend.app.ai.prompts import TASK_INTELLIGENCE_PROMPT
from backend.app.ai.life_engine.context_builder import ContextBuilder


class TaskIntelligence:

    @staticmethod
    def understand(
        current_task: dict,
        edited_task: dict,
    ):

        context = ContextBuilder.build(
            current_task=current_task,
            edited_task=edited_task,
        )

        prompt = (
            TASK_INTELLIGENCE_PROMPT
            + "\n\nContext:\n"
            + json.dumps(context, indent=2)
        )

        client = AIClient()

        response = client.chat(prompt)

        parsed = AIParser.parse(response)

        return parsed