"""Agent 3: Automation Trigger - Sets up and manages automation triggers."""

from typing import Any, Dict, List, Optional, Callable
import json
import os
from datetime import datetime, timedelta
from ..core.base_agent import BaseAgent


class AutomationTriggerAgent(BaseAgent):
    """Agent responsible for setting up and managing automation triggers."""
    
    def __init__(self, agent_id: str = "AutomationTrigger", config: Optional[Dict[str, Any]] = None):
        super().__init__(agent_id, config)
        self.output_dir = config.get('output_dir', 'data') if config else 'data'
        self.triggers: List[Dict[str, Any]] = []
        self.trigger_history: List[Dict[str, Any]] = []
        
    def validate_input(self, input_data: Any) -> bool:
        """Validate input data."""
        if not input_data:
            return False
        
        if isinstance(input_data, dict):
            # Should have analysis results or insights
            return 'analysis_results' in input_data or 'insights' in input_data
        
        return False
    
    def execute(self, input_data: Any) -> Dict[str, Any]:
        """Execute automation trigger setup."""
        self.logger.info("Setting up automation triggers...")
        self.status = "configuring"
        
        try:
            # Extract analysis results
            analysis_results = input_data.get('analysis_results', {})
            insights = input_data.get('insights', [])
            
            # Create triggers based on analysis
            triggers = self._create_triggers(analysis_results, insights)
            
            # Validate triggers
            validated_triggers = self._validate_triggers(triggers)
            
            # Schedule triggers
            scheduled = self._schedule_triggers(validated_triggers)
            
            # Save trigger configuration
            output_file = self._save_triggers(validated_triggers)
            
            result = {
                'status': 'success',
                'agent': self.agent_id,
                'timestamp': datetime.now().isoformat(),
                'triggers_created': len(validated_triggers),
                'triggers_scheduled': scheduled,
                'triggers': validated_triggers,
                'output_file': output_file
            }
            
            self.triggers = validated_triggers
            self.save_result('triggers', validated_triggers)
            self.save_result('output_file', output_file)
            self.status = "completed"
            
            self.logger.info(f"Automation setup completed. Created {len(validated_triggers)} triggers.")
            return result
            
        except Exception as e:
            self.logger.error(f"Error during automation setup: {str(e)}")
            self.status = "error"
            raise
    
    def _create_triggers(self, analysis_results: Dict[str, Any], insights: List[str]) -> List[Dict[str, Any]]:
        """Create triggers based on analysis results."""
        self.logger.info("Creating automation triggers...")
        
        triggers = []
        
        # Trigger 1: Data threshold trigger
        data_count = analysis_results.get('data_count', 0)
        if data_count > 0:
            triggers.append({
                'id': f"trigger_{len(triggers) + 1}",
                'name': 'Data Threshold Monitor',
                'type': 'threshold',
                'condition': {
                    'metric': 'data_count',
                    'operator': '>',
                    'value': data_count * 1.2  # 20% increase
                },
                'action': 'send_alert',
                'enabled': True,
                'created_at': datetime.now().isoformat()
            })
        
        # Trigger 2: Statistical anomaly trigger
        if 'statistics' in analysis_results:
            triggers.append({
                'id': f"trigger_{len(triggers) + 1}",
                'name': 'Statistical Anomaly Detector',
                'type': 'anomaly',
                'condition': {
                    'metric': 'statistical_deviation',
                    'operator': '>',
                    'value': 2.0  # 2 standard deviations
                },
                'action': 'run_analysis',
                'enabled': True,
                'created_at': datetime.now().isoformat()
            })
        
        # Trigger 3: Scheduled trigger
        triggers.append({
            'id': f"trigger_{len(triggers) + 1}",
            'name': 'Scheduled Data Collection',
            'type': 'schedule',
            'condition': {
                'schedule': 'daily',
                'time': '09:00',
                'timezone': 'UTC'
            },
            'action': 'collect_data',
            'enabled': True,
            'created_at': datetime.now().isoformat()
        })
        
        # Trigger 4: Event-based trigger
        triggers.append({
            'id': f"trigger_{len(triggers) + 1}",
            'name': 'New Data Event Handler',
            'type': 'event',
            'condition': {
                'event': 'new_data_received',
                'source': 'any'
            },
            'action': 'process_and_analyze',
            'enabled': True,
            'created_at': datetime.now().isoformat()
        })
        
        # Trigger 5: Insight-based trigger
        if insights:
            triggers.append({
                'id': f"trigger_{len(triggers) + 1}",
                'name': 'Insight Alert System',
                'type': 'insight',
                'condition': {
                    'insight_count': '>',
                    'value': len(insights)
                },
                'action': 'generate_report',
                'enabled': True,
                'created_at': datetime.now().isoformat()
            })
        
        return triggers
    
    def _validate_triggers(self, triggers: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """Validate trigger configurations."""
        self.logger.info("Validating triggers...")
        
        validated = []
        for trigger in triggers:
            # Check required fields
            if all(key in trigger for key in ['id', 'name', 'type', 'condition', 'action']):
                # Add validation status
                trigger['validated'] = True
                trigger['validated_at'] = datetime.now().isoformat()
                validated.append(trigger)
                self.logger.info(f"Trigger validated: {trigger['name']}")
            else:
                self.logger.warning(f"Trigger validation failed: {trigger.get('name', 'unknown')}")
        
        return validated
    
    def _schedule_triggers(self, triggers: List[Dict[str, Any]]) -> int:
        """Schedule triggers for execution."""
        self.logger.info("Scheduling triggers...")
        
        scheduled_count = 0
        
        for trigger in triggers:
            if trigger.get('enabled', False):
                trigger_type = trigger.get('type')
                
                if trigger_type == 'schedule':
                    # Schedule time-based trigger
                    schedule_info = trigger['condition']
                    trigger['next_run'] = self._calculate_next_run(schedule_info)
                    scheduled_count += 1
                    self.logger.info(f"Scheduled trigger: {trigger['name']} at {trigger['next_run']}")
                
                elif trigger_type in ['threshold', 'anomaly', 'event', 'insight']:
                    # These are event-driven, mark as active
                    trigger['status'] = 'active'
                    trigger['monitoring_since'] = datetime.now().isoformat()
                    scheduled_count += 1
                    self.logger.info(f"Activated trigger: {trigger['name']}")
        
        return scheduled_count
    
    def _calculate_next_run(self, schedule_info: Dict[str, Any]) -> str:
        """Calculate next run time for scheduled trigger."""
        schedule_type = schedule_info.get('schedule', 'daily')
        
        now = datetime.now()
        
        if schedule_type == 'daily':
            # Schedule for next day at specified time
            next_run = now + timedelta(days=1)
            next_run = next_run.replace(hour=9, minute=0, second=0, microsecond=0)
        elif schedule_type == 'hourly':
            next_run = now + timedelta(hours=1)
        elif schedule_type == 'weekly':
            next_run = now + timedelta(weeks=1)
        else:
            next_run = now + timedelta(days=1)
        
        return next_run.isoformat()
    
    def _save_triggers(self, triggers: List[Dict[str, Any]]) -> str:
        """Save trigger configuration to file."""
        os.makedirs(self.output_dir, exist_ok=True)
        
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"automation_triggers_{timestamp}.json"
        filepath = os.path.join(self.output_dir, filename)
        
        output = {
            'triggers': triggers,
            'total_triggers': len(triggers),
            'created_at': datetime.now().isoformat()
        }
        
        with open(filepath, 'w') as f:
            json.dump(output, f, indent=2)
        
        self.logger.info(f"Triggers saved to {filepath}")
        return filepath
    
    def check_trigger(self, trigger_id: str, current_data: Dict[str, Any]) -> bool:
        """Check if a trigger condition is met."""
        trigger = next((t for t in self.triggers if t['id'] == trigger_id), None)
        
        if not trigger or not trigger.get('enabled'):
            return False
        
        condition = trigger.get('condition', {})
        trigger_type = trigger.get('type')
        
        # Simple condition checking
        if trigger_type == 'threshold':
            metric = condition.get('metric')
            operator = condition.get('operator')
            value = condition.get('value')
            
            current_value = current_data.get(metric, 0)
            
            if operator == '>':
                return current_value > value
            elif operator == '<':
                return current_value < value
            elif operator == '==':
                return current_value == value
        
        return False
    
    def execute_trigger_action(self, trigger_id: str) -> Dict[str, Any]:
        """Execute the action associated with a trigger."""
        trigger = next((t for t in self.triggers if t['id'] == trigger_id), None)
        
        if not trigger:
            return {'status': 'error', 'message': 'Trigger not found'}
        
        action = trigger.get('action')
        
        # Log trigger execution
        execution_record = {
            'trigger_id': trigger_id,
            'trigger_name': trigger['name'],
            'action': action,
            'executed_at': datetime.now().isoformat()
        }
        
        self.trigger_history.append(execution_record)
        self.logger.info(f"Executed trigger action: {action} for {trigger['name']}")
        
        return {
            'status': 'success',
            'trigger_id': trigger_id,
            'action': action,
            'executed_at': execution_record['executed_at']
        }
    
    def get_triggers(self) -> List[Dict[str, Any]]:
        """Get all configured triggers."""
        return self.triggers
    
    def get_trigger_history(self) -> List[Dict[str, Any]]:
        """Get trigger execution history."""
        return self.trigger_history
