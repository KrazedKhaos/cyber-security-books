#!/usr/bin/env python3
"""
Example usage of the Multi-Agent System.

This script demonstrates how to:
1. Initialize the agent coordinator
2. Register all four agents
3. Execute the pipeline
4. Access results
"""

import sys
import os
import yaml
from datetime import datetime

# Add the multi_agent_system to the path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from multi_agent_system.core.coordinator import AgentCoordinator
from multi_agent_system.agents.data_collector import DataCollectorAgent
from multi_agent_system.agents.analysis_model import AnalysisModelAgent
from multi_agent_system.agents.automation_trigger import AutomationTriggerAgent
from multi_agent_system.agents.report_generator import ReportGeneratorAgent


def load_config(config_path: str = "multi_agent_system/config/system_config.yaml"):
    """Load system configuration from YAML file."""
    try:
        with open(config_path, 'r') as f:
            return yaml.safe_load(f)
    except FileNotFoundError:
        print(f"Config file not found: {config_path}")
        return None


def main():
    """Main execution function."""
    print("=" * 80)
    print("Multi-Agent System - Example Execution".center(80))
    print("=" * 80)
    print()
    
    # Load configuration
    config = load_config()
    if not config:
        print("Using default configuration...")
        config = {}
    
    # Initialize coordinator
    print("Initializing Agent Coordinator...")
    coordinator = AgentCoordinator(config.get('system', {}))
    print("✓ Coordinator initialized\n")
    
    # Create and register agents
    print("Registering agents...")
    
    # Agent 1: Data Collector
    agent1_config = config.get('agents', {}).get('data_collector', {}).get('config', {})
    agent1 = DataCollectorAgent(config=agent1_config)
    coordinator.register_agent(agent1)
    print(f"✓ Registered: {agent1.agent_id}")
    
    # Agent 2: Analysis Model
    agent2_config = config.get('agents', {}).get('analysis_model', {}).get('config', {})
    agent2 = AnalysisModelAgent(config=agent2_config)
    coordinator.register_agent(agent2)
    print(f"✓ Registered: {agent2.agent_id}")
    
    # Agent 3: Automation Trigger
    agent3_config = config.get('agents', {}).get('automation_trigger', {}).get('config', {})
    agent3 = AutomationTriggerAgent(config=agent3_config)
    coordinator.register_agent(agent3)
    print(f"✓ Registered: {agent3.agent_id}")
    
    # Agent 4: Report Generator
    agent4_config = config.get('agents', {}).get('report_generator', {}).get('config', {})
    agent4 = ReportGeneratorAgent(config=agent4_config)
    coordinator.register_agent(agent4)
    print(f"✓ Registered: {agent4.agent_id}\n")
    
    # Prepare initial data
    print("Preparing initial data...")
    initial_data = {
        'sources': ['database', 'api', 'sensor'],
        'query': {
            'limit': 10,
            'endpoint': '/api/data',
            'sensor_id': 'sensor_001',
            'samples': 5
        }
    }
    print("✓ Initial data prepared\n")
    
    # Execute pipeline
    print("=" * 80)
    print("Executing Agent Pipeline".center(80))
    print("=" * 80)
    print()
    
    agent_order = config.get('pipeline', {}).get('execution_order', [
        'DataCollector',
        'AnalysisModel',
        'AutomationTrigger',
        'ReportGenerator'
    ])
    
    results = coordinator.execute_pipeline(initial_data, agent_order)
    
    # Display results
    print("\n" + "=" * 80)
    print("Execution Results".center(80))
    print("=" * 80)
    print()
    
    print(f"Overall Status: {results['success']}")
    print(f"Execution Time: {results['execution_time']:.2f} seconds")
    print(f"Agents Executed: {len(results['agent_results'])}")
    
    if results['errors']:
        print(f"\nErrors: {len(results['errors'])}")
        for error in results['errors']:
            print(f"  - {error}")
    else:
        print("\n✓ No errors encountered")
    
    # Display agent-specific results
    print("\n" + "-" * 80)
    print("Agent Results Summary:")
    print("-" * 80)
    
    for agent_id, result in results['agent_results'].items():
        print(f"\n{agent_id}:")
        if isinstance(result, dict):
            if 'data_count' in result:
                print(f"  - Data collected: {result['data_count']} items")
            if 'data_analyzed' in result:
                print(f"  - Data analyzed: {result['data_analyzed']} items")
            if 'insights' in result:
                print(f"  - Insights generated: {len(result['insights'])}")
            if 'triggers_created' in result:
                print(f"  - Triggers created: {result['triggers_created']}")
            if 'report_files' in result:
                print(f"  - Reports generated: {len(result['report_files'])}")
                for report_file in result['report_files']:
                    print(f"    • {report_file}")
    
    # Display system status
    print("\n" + "=" * 80)
    print("System Status".center(80))
    print("=" * 80)
    print()
    
    status = coordinator.get_system_status()
    print(f"Total Agents: {status['coordinator']['total_agents']}")
    print(f"Total Messages: {status['coordinator']['total_messages']}")
    print(f"Execution Count: {status['coordinator']['execution_count']}")
    
    print("\nAgent Status:")
    for agent_id, agent_status in status['agents'].items():
        print(f"  - {agent_id}: {agent_status['status']}")
    
    # Save execution log
    log_file = f"logs/execution_log_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
    os.makedirs('logs', exist_ok=True)
    coordinator.save_execution_log(log_file)
    print(f"\n✓ Execution log saved to: {log_file}")
    
    print("\n" + "=" * 80)
    print("Execution Complete".center(80))
    print("=" * 80)


if __name__ == "__main__":
    main()
