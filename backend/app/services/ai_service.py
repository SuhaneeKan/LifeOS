from backend.app.ai.client import AIClient


class AIService:

    @staticmethod
    def chat(message: str):
        client = AIClient()
        return client.chat(message)