from typing import Any, Dict
from agents.base_agent import BaseAgent

class IntentAgent(BaseAgent):
    def __init__(self):
        super().__init__("IntentAgent")
        self.intent_keywords = {
            "set_reminder": ["remind", "reminder", "call", "don't forget"],
            "schedule_meeting": ["schedule", "meeting", "appointment", "calendar"],
            "query_history": ["yesterday", "did I do", "history", "past"],
            "greeting": ["hello", "hi", "hey", "good morning"]
        }

    def process(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        query = input_data.get("query", "").lower()
        detected_intent = "general_query"
        best_score = 0

        for intent, keywords in self.intent_keywords.items():
            score = sum(1 for keyword in keywords if keyword in query)
            if score > best_score:
                best_score = score
                detected_intent = intent

        result = {"intent": detected_intent}
        self.log_io(input_data, result)
        return result
