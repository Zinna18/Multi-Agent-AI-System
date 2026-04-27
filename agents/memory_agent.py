import numpy as np
from typing import Any, Dict, List
from agents.base_agent import BaseAgent
import os

class MemoryAgent(BaseAgent):
    def __init__(self):
        super().__init__("MemoryAgent")
        self.model = None
        self.dimension = 384  # Dimension for MiniLM-L6-v2
        import faiss
        self.index = faiss.IndexFlatL2(self.dimension)
        self.memory_store = []
        self._mock_initialized = False

    def _get_model(self):
        if self.model is None:
            self.logger.info("Loading SentenceTransformer model 'all-MiniLM-L6-v2'...")
            from sentence_transformers import SentenceTransformer
            self.model = SentenceTransformer('all-MiniLM-L6-v2')
        return self.model

    def _initialize_mock_memory(self):
        if self._mock_initialized:
            return
        self._mock_initialized = True
        initial_data = [
            "Yesterday, I finalized the AI system architecture and started implementing the agents.",
            "I have a recurring meeting every Monday at 9 AM.",
            "My favorite programming language is Python.",
            "John is the project manager for the AI assistant project."
        ]
        self.add_memory(initial_data)

    def add_memory(self, texts: List[str]):
        if not texts:
            return
        model = self._get_model()
        embeddings = model.encode(texts)
        self.index.add(np.array(embeddings).astype('float32'))
        self.memory_store.extend(texts)

    def process(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        self._initialize_mock_memory()
        query = input_data.get("query", "")
        context = "No relevant memory found."

        if query and self.memory_store:
            model = self._get_model()
            query_embedding = model.encode([query])
            D, I = self.index.search(np.array(query_embedding).astype('float32'), k=1)
            
            # Simple threshold for relevance (Euclidean distance)
            if D[0][0] < 1.5:  
                context = self.memory_store[I[0][0]]

        result = {"memory_context": context}
        self.log_io(input_data, result)
        return result
