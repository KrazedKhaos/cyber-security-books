"""Core components for the multi-agent system."""

from .base_agent import BaseAgent
from .coordinator import AgentCoordinator
from .message import Message, MessageType

__all__ = ['BaseAgent', 'AgentCoordinator', 'Message', 'MessageType']
