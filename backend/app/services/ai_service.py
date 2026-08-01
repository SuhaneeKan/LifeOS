from backend.app.ai.client import AIClient
from backend.app.ai.parser import AIParser
from backend.app.ai.normalizer import Normalizer
from backend.app.ai.intent_router import IntentRouter


class AIService:

    @staticmethod
    def chat(message: str, db):

        client = AIClient()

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