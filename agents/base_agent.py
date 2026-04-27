from abc import ABC, abstractmethod
from typing import Any, Dict
from utils.logger import setup_logger

class BaseAgent(ABC):
    def __init__(self, name: str):
        self.name = name
        self.logger = setup_logger(self.name)

    @abstractmethod
    def process(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Process the input data and return a structured JSON output.
        """
        pass

    def log_io(self, input_data: Any, output_data: Any):
        self.logger.info(f"Input: {input_data}")
        self.logger.info(f"Output: {output_data}")
