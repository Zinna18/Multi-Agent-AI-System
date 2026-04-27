from typing import Dict, Any
from agents.intent_agent import IntentAgent
from agents.entity_agent import EntityAgent
from agents.memory_agent import MemoryAgent
from agents.action_agent import ActionAgent
from llm.groq_client import GroqClient
from utils.logger import setup_logger

class Coordinator:
    def __init__(self):
        self.logger = setup_logger("Coordinator")
        self.intent_agent = IntentAgent()
        self.entity_agent = EntityAgent()
        self.memory_agent = MemoryAgent()
        self.action_agent = ActionAgent()
        self.llm_client = GroqClient()

    def run(self, user_query: str) -> Dict[str, Any]:
        self.logger.info(f"Processing query: {user_query}")
        
        # Initialize context with user query
        context = {"query": user_query}

        # Step 1: Intent Classification
        intent_output = self.intent_agent.process(context)
        context.update(intent_output)

        # Step 2: Entity Extraction
        entity_output = self.entity_agent.process(context)
        context.update(entity_output)

        # Step 3: Memory Retrieval
        memory_output = self.memory_agent.process(context)
        context.update(memory_output)

        # Step 4: Action Execution
        action_output = self.action_agent.process(context)
        context.update(action_output)

        # Step 5: Final LLM Response
        final_response = self.llm_client.generate_response(context)
        
        return {
            "query": user_query,
            "intent": context.get("intent", ""),
            "entities": context.get("entities", {}),
            "memory": context.get("memory_context", ""),
            "action": context.get("action_result", ""),
            "response": final_response or ""
        }
