"""Coordinator for managing multiple agents and their interactions."""

from typing import Dict, List, Any, Optional
import logging
from datetime import datetime
import json
from .base_agent import BaseAgent
from .message import Message, MessageType


class AgentCoordinator:
    """Coordinates multiple agents and manages their communication."""
    
    def __init__(self, config: Optional[Dict[str, Any]] = None):
        self.config = config or {}
        self.agents: Dict[str, BaseAgent] = {}
        self.message_history: List[Message] = []
        self.execution_log: List[Dict[str, Any]] = []
        self.logger = self._setup_logger()
        self.created_at = datetime.now()
        
    def _setup_logger(self) -> logging.Logger:
        """Set up logger for the coordinator."""
        logger = logging.getLogger("AgentCoordinator")
        logger.setLevel(logging.INFO)
        
        if not logger.handlers:
            handler = logging.StreamHandler()
            formatter = logging.Formatter(
                '%(asctime)s - COORDINATOR - %(levelname)s - %(message)s'
            )
            handler.setFormatter(formatter)
            logger.addHandler(handler)
        
        return logger
    
    def register_agent(self, agent: BaseAgent) -> None:
        """Register an agent with the coordinator."""
        self.agents[agent.agent_id] = agent
        self.logger.info(f"Registered agent: {agent.agent_id}")
    
    def unregister_agent(self, agent_id: str) -> None:
        """Unregister an agent from the coordinator."""
        if agent_id in self.agents:
            del self.agents[agent_id]
            self.logger.info(f"Unregistered agent: {agent_id}")
    
    def get_agent(self, agent_id: str) -> Optional[BaseAgent]:
        """Get an agent by ID."""
        return self.agents.get(agent_id)
    
    def send_message(self, message: Message) -> bool:
        """Send a message from one agent to another."""
        receiver = self.agents.get(message.receiver)
        if receiver:
            receiver.receive_message(message)
            self.message_history.append(message)
            self.logger.info(f"Message delivered: {message.sender} -> {message.receiver}")
            return True
        else:
            self.logger.error(f"Receiver not found: {message.receiver}")
            return False
    
    def broadcast_message(
        self,
        sender_id: str,
        message_type: MessageType,
        content: Any,
        exclude_sender: bool = True
    ) -> None:
        """Broadcast a message to all agents."""
        sender = self.agents.get(sender_id)
        if not sender:
            self.logger.error(f"Sender not found: {sender_id}")
            return
        
        for agent_id, agent in self.agents.items():
            if exclude_sender and agent_id == sender_id:
                continue
            message = sender.send_message(agent_id, message_type, content)
            self.send_message(message)
    
    def execute_pipeline(self, initial_data: Any, agent_order: List[str]) -> Dict[str, Any]:
        """Execute agents in a pipeline sequence."""
        self.logger.info(f"Starting pipeline execution with {len(agent_order)} agents")
        
        results = {
            'success': True,
            'agent_results': {},
            'errors': [],
            'execution_time': None
        }
        
        start_time = datetime.now()
        current_data = initial_data
        
        for agent_id in agent_order:
            agent = self.agents.get(agent_id)
            if not agent:
                error_msg = f"Agent not found: {agent_id}"
                self.logger.error(error_msg)
                results['errors'].append(error_msg)
                results['success'] = False
                break
            
            try:
                self.logger.info(f"Executing agent: {agent_id}")
                agent.status = "running"
                
                # Validate input
                if not agent.validate_input(current_data):
                    raise ValueError(f"Invalid input for agent {agent_id}")
                
                # Execute agent
                agent_result = agent.execute(current_data)
                agent.status = "completed"
                
                # Store result
                results['agent_results'][agent_id] = agent_result
                current_data = agent_result
                
                # Log execution
                self.execution_log.append({
                    'agent_id': agent_id,
                    'timestamp': datetime.now().isoformat(),
                    'status': 'success'
                })
                
                self.logger.info(f"Agent {agent_id} completed successfully")
                
            except Exception as e:
                error_msg = f"Error in agent {agent_id}: {str(e)}"
                self.logger.error(error_msg)
                agent.status = "error"
                results['errors'].append(error_msg)
                results['success'] = False
                
                self.execution_log.append({
                    'agent_id': agent_id,
                    'timestamp': datetime.now().isoformat(),
                    'status': 'error',
                    'error': str(e)
                })
                break
        
        end_time = datetime.now()
        results['execution_time'] = (end_time - start_time).total_seconds()
        
        self.logger.info(f"Pipeline execution completed in {results['execution_time']:.2f}s")
        return results
    
    def get_system_status(self) -> Dict[str, Any]:
        """Get status of all agents and the coordinator."""
        return {
            'coordinator': {
                'created_at': self.created_at.isoformat(),
                'total_agents': len(self.agents),
                'total_messages': len(self.message_history),
                'execution_count': len(self.execution_log)
            },
            'agents': {
                agent_id: agent.get_status()
                for agent_id, agent in self.agents.items()
            }
        }
    
    def save_execution_log(self, filepath: str) -> None:
        """Save execution log to a file."""
        with open(filepath, 'w') as f:
            json.dump(self.execution_log, f, indent=2)
        self.logger.info(f"Execution log saved to {filepath}")
    
    def clear_history(self) -> None:
        """Clear message and execution history."""
        self.message_history.clear()
        self.execution_log.clear()
        self.logger.info("History cleared")
