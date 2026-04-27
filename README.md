# Multi-Agent AI Assistant System

This is a modular AI system built with Python, FastAPI, and several specialized agents to provide a structured and scalable conversational experience.

## Architecture
The system follows a **Coordinated Multi-Agent Design** rather than a single linear pipeline. This allows for:
- **Separation of Concerns**: Each agent (Intent, Entity, Memory, Action) has a single responsibility.
- **Scalability**: New agents (e.g., Sentiment Agent, Web Search Agent) can be added easily without breaking existing logic.
- **Traceability**: Each step of the process is logged with specific inputs and outputs.

### Role of Each Agent:
1. **Intent Agent**: Uses rule-based logic to classify the user's goal (e.g., scheduling, reminding, querying history).
2. **Entity Agent**: Uses spaCy NLP to extract key information like names, dates, and times.
3. **Memory Agent**: Uses a FAISS vector database to retrieve historical context relevant to the query.
4. **Action Agent**: Executes logic or "mock" operations based on the intent and entities.
5. **Coordinator**: Orchestrates the flow, passing data between agents and finally to the LLM (Groq) for the response.

## Prerequisites
- Python 3.9+
- Groq API Key (included in code)

## Installation & Setup

1. **Install Dependencies & NLP Models**:
   Run the setup script:
   ```bash
   python setup_manual.py
   ```

2. **Run the Server**:
   Start the FastAPI application:
   ```bash
   python runner.py
   ```

3. **Access the API**:
   - The server runs at: `http://127.0.0.1:8000`
   - Interactive Docs: `http://127.0.0.1:8000/docs`

## Sample Requests

### 1. Schedule a Meeting
**URL**: `POST /chat`
**Body**:
```json
{
  "query": "Schedule a meeting tomorrow at 10 AM"
}
```

### 2. Set a Reminder
**Body**:
```json
{
  "query": "Remind me to call John"
}
```

### 3. Query History
**Body**:
```json
{
  "query": "What did I do yesterday?"
}
```

## Folder Structure
- `agents/`: Contains specialized agent logic.
- `coordinator/`: Logic for agent orchestration.
- `llm/`: LLM client (Groq) integration.
- `api/`: FastAPI route definitions.
- `utils/`: Shared utilities like logging.
