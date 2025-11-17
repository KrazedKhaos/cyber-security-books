"""Message passing system for agent communication."""

from enum import Enum
from typing import Any, Dict, Optional
from datetime import datetime
import json


class MessageType(Enum):
    """Types of messages that can be passed between agents."""
    DATA = "data"
    COMMAND = "command"
    STATUS = "status"
    ERROR = "error"
    RESULT = "result"


class Message:
    """Message object for inter-agent communication."""
    
    def __init__(
        self,
        sender: str,
        receiver: str,
        message_type: MessageType,
        content: Any,
        metadata: Optional[Dict[str, Any]] = None
    ):
        self.sender = sender
        self.receiver = receiver
        self.message_type = message_type
        self.content = content
        self.metadata = metadata or {}
        self.timestamp = datetime.now()
        self.message_id = f"{sender}_{receiver}_{self.timestamp.timestamp()}"
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert message to dictionary."""
        return {
            'message_id': self.message_id,
            'sender': self.sender,
            'receiver': self.receiver,
            'message_type': self.message_type.value,
            'content': self.content,
            'metadata': self.metadata,
            'timestamp': self.timestamp.isoformat()
        }
    
    def to_json(self) -> str:
        """Convert message to JSON string."""
        return json.dumps(self.to_dict(), indent=2)
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'Message':
        """Create message from dictionary."""
        msg = cls(
            sender=data['sender'],
            receiver=data['receiver'],
            message_type=MessageType(data['message_type']),
            content=data['content'],
            metadata=data.get('metadata', {})
        )
        msg.message_id = data['message_id']
        msg.timestamp = datetime.fromisoformat(data['timestamp'])
        return msg
    
    def __repr__(self) -> str:
        return f"Message({self.sender} -> {self.receiver}: {self.message_type.value})"
