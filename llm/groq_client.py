import os
from groq import Groq
from typing import Dict, Any
from utils.logger import setup_logger


class GroqClient:
    def __init__(self):
        self.logger = setup_logger("GroqClient")
        self.api_key = os.environ.get("GROQ_API_KEY")  # ⚠️ never hardcode in production
        self.client = Groq(api_key=self.api_key)

    def generate_response(self, context: Dict[str, Any]) -> str:

        intent = context.get("intent", "")

        # ✅ 1. HANDLE SIMPLE INTENTS (NO LLM NEEDED)
        if intent == "greeting":
            return "Hello! How can I assist you today?"
        
        if intent == "goodbye":
            return "Goodbye! Have a great day!"
        
        if intent == "thanks":
            return "You're welcome! Let me know if you need anything else."

        # ✅ 2. CLEAN & STRONG PROMPT
        prompt = f"""
You are an intelligent AI assistant.

Generate a clear, helpful, and natural response.

Context:
- User Query: {context.get('query')}
- Intent: {context.get('intent')}
- Entities: {context.get('entities')}
- Memory: {context.get('memory_context')}
- Action Result: {context.get('action_result')}

Rules:
- If action result exists, include it in the response
- Be concise and user-friendly
- Do not mention errors unless absolutely necessary

Response:
"""

        try:
            chat_completion = self.client.chat.completions.create(
                model="llama-3.1-8b-instant",
                messages=[
                    {
                        "role": "system",
                        "content": "You are a professional AI assistant."
                    },
                    {
                        "role": "user",
                        "content": prompt,
                    }
                ],
                temperature=0.5,  # balanced output
                max_tokens=200
            )

            response = chat_completion.choices[0].message.content.strip()

            # ✅ 3. SAFETY CHECK
            if not response or "error" in response.lower():
                return "I'm here to help! Could you please rephrase your request?"

            return response

        except Exception as e:
            self.logger.error(f"Groq Error: {e}")

            # ✅ 4. SMART FALLBACK (NOT GENERIC ERROR)
            return "I'm having trouble processing that right now. Please try again."