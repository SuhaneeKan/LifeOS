from openai import OpenAI

from backend.app.core.config import settings
from backend.app.ai.prompts import SYSTEM_PROMPT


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
                    "content": SYSTEM_PROMPT,
                },
                {
                    "role": "user",
                    "content": message,
                },
            ],
        )

        content = response.choices[0].message.content

        print("\n" + "=" * 70)
        print("USER INPUT:")
        print(message)
        print("=" * 70)

        print("\nRAW LLM RESPONSE:")
        print(content)
        print("=" * 70 + "\n")

        return content