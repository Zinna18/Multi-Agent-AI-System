import json
from typing import Any, Dict
from agents.base_agent import BaseAgent

class EntityAgent(BaseAgent):
    def __init__(self):
        super().__init__("EntityAgent")
        self.client = None

    def _get_client(self):
        if self.client is None:
            import os
            from groq import Groq
            self.api_key = os.environ.get("GROQ_API_KEY")
            self.client = Groq(api_key=self.api_key)
        return self.client

    def process(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        query = input_data.get("query", "")
        intent = input_data.get("intent", "")
        entities = {}

        client = self._get_client()
        prompt = f"""
Extract key entities from this user query based on the intent '{intent}'.
Query: '{query}'
Return ONLY a valid JSON object mapping entity types (like PERSON, TIME, DATE, LOCATION) to their exact values from the text.
Example: {{"PERSON": "ram", "TIME": "9pm"}}
"""
        try:
            chat_completion = client.chat.completions.create(
                model="llama-3.1-8b-instant",
                messages=[
                    {"role": "system", "content": "You are a precise JSON entity extractor. Respond with only valid JSON."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.1,
                response_format={"type": "json_object"}
            )
            response_text = chat_completion.choices[0].message.content.strip()
            entities = json.loads(response_text)
        except Exception as e:
            self.logger.error(f"LLM Entity Extraction Error: {e}")

        result = {"entities": entities}
        self.log_io(input_data, result)
        return result
