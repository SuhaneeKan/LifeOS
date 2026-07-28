from openai import OpenAI

from backend.app.core.config import settings


class AIClient:
    def __init__(self):
        self.client = OpenAI(
            api_key=settings.OPENROUTER_API_KEY,
            base_url=settings.OPENROUTER_BASE_URL,
        )

    def chat(self, message: str) -> str:
        response = self.client.chat.completions.create(
            model="openai/gpt-oss-20b:free",
            messages=[
                {
                    "role": "system",
                    "content": (
                        "You are LifeOS, an intelligent executive assistant. "
                        "Be concise, helpful, and professional."
                    ),
                },
                {
                    "role": "user",
                    "content": message,
                },
            ],
        )

        return response.choices[0].message.content