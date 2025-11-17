"""Base agent class for all agents in the system."""

from abc import ABC, abstractmethod
from typing import Any, Dict, List, Optional
from datetime import datetime
import logging
import json
from .message import Message, MessageType


class BaseAgent(ABC):
    """Abstract base class for all agents."""
    
    def __init__(self, agent_id: str, config: Optional[Dict[str, Any]] = None):
        self.agent_id = agent_id
        self.config = config or {}
        self.status = "initialized"
        self.message_queue: List[Message] = []
        self.results: Dict[str, Any] = {}
        self.logger = self._setup_logger()
        self.created_at = datetime.now()
        
    def _setup_logger(self) -> logging.Logger:
        """Set up logger for the agent."""
        logger = logging.getLogger(f"Agent.{self.agent_id}")
        logger.setLevel(logging.INFO)
        
        if not logger.handlers:
            handler = logging.StreamHandler()
            formatter = logging.Formatter(
                f'%(asctime)s - {self.agent_id} - %(levelname)s - %(message)s'
            )
            handler.setFormatter(formatter)
            logger.addHandler(handler)
        
        return logger
    
    @abstractmethod
    def execute(self, input_data: Any) -> Any:
        """Execute the agent's main task."""
        pass
    
    @abstractmethod
    def validate_input(self, input_data: Any) -> bool:
        """Validate input data before processing."""
        pass
    
    def receive_message(self, message: Message) -> None:
        """Receive a message from another agent."""
        self.logger.info(f"Received message from {message.sender}")
        self.message_queue.append(message)
    
    def send_message(
        self,
        receiver: str,
        message_type: MessageType,
        content: Any,
        metadata: Optional[Dict[str, Any]] = None
    ) -> Message:
        """Create and return a message to be sent to another agent."""
        message = Message(
            sender=self.agent_id,
            receiver=receiver,
            message_type=message_type,
            content=content,
            metadata=metadata
        )
        self.logger.info(f"Sending message to {receiver}")
        return message
    
    def get_status(self) -> Dict[str, Any]:
        """Get current status of the agent."""
        return {
            'agent_id': self.agent_id,
            'status': self.status,
            'message_queue_size': len(self.message_queue),
            'results_count': len(self.results),
            'created_at': self.created_at.isoformat()
        }
    
    def save_result(self, key: str, value: Any) -> None:
        """Save a result for later retrieval."""
        self.results[key] = value
        self.logger.info(f"Saved result: {key}")
    
    def get_result(self, key: str) -> Optional[Any]:
        """Retrieve a saved result."""
        return self.results.get(key)
    
    def clear_messages(self) -> None:
        """Clear the message queue."""
        self.message_queue.clear()
        self.logger.info("Message queue cleared")
    
    def __repr__(self) -> str:
        return f"{self.__class__.__name__}(id={self.agent_id}, status={self.status})"
