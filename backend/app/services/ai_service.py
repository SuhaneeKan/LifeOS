from backend.app.ai.client import AIClient
from backend.app.ai.parser import AIParser
from backend.app.ai.normalizer import Normalizer
from backend.app.ai.intent_router import IntentRouter


class AIService:

    @staticmethod
    def chat(message: str, db):

        client = AIClient()
        @staticmethod
        def update_task(current_task: dict, edited_text: str):

            client = AIClient()

            prompt = f"""
        You are updating an existing task.

        Current Task:
        {current_task}

        The user edited the task title to:

        {edited_text}

        Return ONLY valid JSON.

        Update fields only if the user clearly changed them.

        Do not invent dates or times.

        If a field is unchanged, keep its original value.

        Return JSON only.
        """

            ai_response = client.chat(prompt)

            parsed = AIParser.parse(ai_response)

            return parsed
        ai_response = client.chat(message)

        parsed = AIParser.parse(ai_response)
        print(parsed)

        print("\n" + "=" * 70)
        print("PARSED AI JSON")
        print(parsed)
        print("=" * 70)

        parsed = Normalizer.normalize(parsed)

        print("\n" + "=" * 70)
        print("NORMALIZED JSON")
        print(parsed)
        print("=" * 70)

        return IntentRouter.execute(parsed, db)