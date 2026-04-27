from typing import Any, Dict
from agents.base_agent import BaseAgent

class ActionAgent(BaseAgent):
    def __init__(self):
        super().__init__("ActionAgent")

    def process(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        intent = input_data.get("intent", "general_query")
        entities = input_data.get("entities", {})
        
        action_status = "No specific action required."
        
        if intent == "schedule_meeting":
            time = entities.get("TIME", "an unspecified time")
            date = entities.get("DATE", "today")
            action_status = f"SUCCESS: Scheduled a meeting on {date} at {time}."
            
        elif intent == "set_reminder":
            person = entities.get("PERSON", "someone")
            date = entities.get("DATE", "soon")
            action_status = f"SUCCESS: Set a reminder to call {person} on {date}."
            
        elif intent == "query_history":
            action_status = "SUCCESS: Retrieved historical context from memory."

        result = {"action_result": action_status}
        self.log_io(input_data, result)
        return result
