import json
import re


class AIParser:

    @staticmethod
    def parse(response: str):

        # Remove markdown code fences if present
        response = response.strip()

        if response.startswith("```"):
            response = re.sub(r"^```(?:json)?", "", response)
            response = response.replace("```", "").strip()

        # Fix common LLM JSON mistakes

        # Remove trailing commas
        response = re.sub(r",\s*}", "}", response)
        response = re.sub(r",\s*]", "]", response)

        # Fix accidental quote after null
        response = response.replace('null"}', 'null}')

        try:
            return json.loads(response)

        except json.JSONDecodeError as e:

            print("\nJSON PARSE ERROR")
            print(e)
            print("RAW RESPONSE:")
            print(response)

            return {
                "intent": "general_chat",
                "response": response
            }