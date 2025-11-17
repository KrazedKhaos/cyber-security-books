"""
Multi-Agent System
A modular system with 4 specialized agents for data processing, analysis, automation, and reporting.
"""

__version__ = "1.0.0"
__author__ = "Multi-Agent System"

from .core.base_agent import BaseAgent
from .core.coordinator import AgentCoordinator
from .agents.data_collector import DataCollectorAgent
from .agents.analysis_model import AnalysisModelAgent
from .agents.automation_trigger import AutomationTriggerAgent
from .agents.report_generator import ReportGeneratorAgent

__all__ = [
    'BaseAgent',
    'AgentCoordinator',
    'DataCollectorAgent',
    'AnalysisModelAgent',
    'AutomationTriggerAgent',
    'ReportGeneratorAgent',
]
