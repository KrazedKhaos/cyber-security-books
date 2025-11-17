"""Agent implementations for the multi-agent system."""

from .data_collector import DataCollectorAgent
from .analysis_model import AnalysisModelAgent
from .automation_trigger import AutomationTriggerAgent
from .report_generator import ReportGeneratorAgent

__all__ = [
    'DataCollectorAgent',
    'AnalysisModelAgent',
    'AutomationTriggerAgent',
    'ReportGeneratorAgent',
]
