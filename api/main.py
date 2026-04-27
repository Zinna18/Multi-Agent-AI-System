import os
os.environ["TF_ENABLE_ONEDNN_OPTS"] = "0"
os.environ["TF_CPP_MIN_LOG_LEVEL"] = "3"

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from coordinator.orchestrator import Coordinator
from utils.logger import setup_logger

app = FastAPI(title="Multi-Agent AI Assistant")
logger = setup_logger("API")
coordinator = Coordinator()

class ChatRequest(BaseModel):
    query: str

class ChatResponse(BaseModel):
    query: str
    intent: str
    entities: dict
    memory: str
    action: str
    response: str

@app.get("/")
def health_check():
    return {"status": "online", "message": "Multi-Agent System is running"}

@app.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):
    try:
        if not request.query:
            raise HTTPException(status_code=400, detail="Query cannot be empty")
        
        result = coordinator.run(request.query)
        return result
    except Exception as e:
        logger.error(f"Error in /chat endpoint: {e}")
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
