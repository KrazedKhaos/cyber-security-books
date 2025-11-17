# Multi-Agent System

A modular Python-based multi-agent system that splits tasks across four specialized agents for data processing, analysis, automation, and reporting.

## System Architecture

The system consists of four specialized agents coordinated by a central coordinator:

### Agent 1: Data Collector
**Purpose:** Gather raw data from various sources
- Supports multiple data sources (database, API, files, sensors)
- Configurable data collection parameters
- Automatic data validation and storage
- Output: Collected data in JSON format

### Agent 2: Analysis Model
**Purpose:** Prepare and apply analysis models to collected data
- Multiple analysis types: statistical, classification, predictive
- Automatic model selection based on data characteristics
- Generates actionable insights
- Output: Analysis results and insights

### Agent 3: Automation Trigger
**Purpose:** Set up and manage automation triggers
- Creates triggers based on analysis results
- Supports multiple trigger types: threshold, schedule, event, anomaly
- Automatic trigger validation and scheduling
- Output: Configured automation triggers

### Agent 4: Report Generator
**Purpose:** Create comprehensive reports from processed data
- Compiles data from all previous agents
- Generates executive summaries
- Multiple output formats (JSON, text)
- Output: Comprehensive reports with recommendations

## Directory Structure

```
multi_agent_system/
├── __init__.py
├── core/
│   ├── __init__.py
│   ├── base_agent.py       # Base agent class
│   ├── coordinator.py      # Agent coordinator
│   └── message.py          # Message passing system
├── agents/
│   ├── __init__.py
│   ├── data_collector.py   # Agent 1
│   ├── analysis_model.py   # Agent 2
│   ├── automation_trigger.py # Agent 3
│   └── report_generator.py # Agent 4
├── config/
│   └── system_config.yaml  # System configuration
├── data/                   # Data storage
├── reports/                # Generated reports
└── logs/                   # Execution logs
```

## Installation

### Prerequisites
- Python 3.9 or higher
- pip package manager

### Setup

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Verify installation:
```bash
python3 -c "import multi_agent_system; print('Installation successful!')"
```

## Usage

### Basic Usage

Run the example script to see the system in action:

```bash
python3 example_usage.py
```

### Custom Usage

```python
from multi_agent_system.core.coordinator import AgentCoordinator
from multi_agent_system.agents.data_collector import DataCollectorAgent
from multi_agent_system.agents.analysis_model import AnalysisModelAgent
from multi_agent_system.agents.automation_trigger import AutomationTriggerAgent
from multi_agent_system.agents.report_generator import ReportGeneratorAgent

# Initialize coordinator
coordinator = AgentCoordinator()

# Create and register agents
agent1 = DataCollectorAgent(config={'data_sources': ['database', 'api']})
agent2 = AnalysisModelAgent(config={'model_type': 'statistical'})
agent3 = AutomationTriggerAgent()
agent4 = ReportGeneratorAgent(config={'report_format': 'json'})

coordinator.register_agent(agent1)
coordinator.register_agent(agent2)
coordinator.register_agent(agent3)
coordinator.register_agent(agent4)

# Prepare initial data
initial_data = {
    'sources': ['database', 'api'],
    'query': {'limit': 10}
}

# Execute pipeline
results = coordinator.execute_pipeline(
    initial_data,
    ['DataCollector', 'AnalysisModel', 'AutomationTrigger', 'ReportGenerator']
)

# Access results
print(f"Success: {results['success']}")
print(f"Execution time: {results['execution_time']} seconds")
```

## Configuration

Edit `multi_agent_system/config/system_config.yaml` to customize:

- Agent settings
- Data sources
- Analysis model types
- Report formats
- Pipeline execution order
- Output directories

### Example Configuration

```yaml
agents:
  data_collector:
    config:
      data_sources:
        - "database"
        - "api"
      output_dir: "data"
      
  analysis_model:
    config:
      model_type: "statistical"  # Options: statistical, classification, predictive
      
  report_generator:
    config:
      report_format: "json"  # Options: json, html, pdf
      output_dir: "reports"
```

## Features

### Core Features
- **Modular Architecture:** Each agent is independent and can be used standalone
- **Message Passing:** Agents communicate through a structured message system
- **Pipeline Execution:** Sequential execution with data flow between agents
- **Error Handling:** Comprehensive error handling and logging
- **Configurable:** Highly configurable through YAML files
- **Extensible:** Easy to add new agents or modify existing ones

### Agent Features

#### Data Collector
- Multiple data source support
- Configurable query parameters
- Automatic data validation
- Data persistence

#### Analysis Model
- Multiple analysis types
- Automatic model selection
- Insight generation
- Statistical analysis

#### Automation Trigger
- Multiple trigger types
- Automatic scheduling
- Trigger validation
- Execution history

#### Report Generator
- Comprehensive reporting
- Multiple output formats
- Executive summaries
- Recommendations

## Output Files

The system generates several output files:

### Data Files (in `data/` directory)
- `collected_data_YYYYMMDD_HHMMSS.json` - Raw collected data
- `analysis_results_YYYYMMDD_HHMMSS.json` - Analysis results
- `automation_triggers_YYYYMMDD_HHMMSS.json` - Trigger configurations

### Report Files (in `reports/` directory)
- `report_YYYYMMDD_HHMMSS.json` - Complete report in JSON format
- `report_summary_YYYYMMDD_HHMMSS.txt` - Text summary of the report

### Log Files (in `logs/` directory)
- `execution_log_YYYYMMDD_HHMMSS.json` - Execution history

## API Reference

### AgentCoordinator

```python
coordinator = AgentCoordinator(config)
coordinator.register_agent(agent)
coordinator.execute_pipeline(initial_data, agent_order)
coordinator.get_system_status()
```

### BaseAgent

All agents inherit from `BaseAgent` and implement:

```python
agent.execute(input_data)  # Main execution method
agent.validate_input(input_data)  # Input validation
agent.get_status()  # Get agent status
agent.save_result(key, value)  # Save results
```

## Extending the System

### Adding a New Agent

1. Create a new agent class inheriting from `BaseAgent`:

```python
from multi_agent_system.core.base_agent import BaseAgent

class MyCustomAgent(BaseAgent):
    def __init__(self, agent_id="MyAgent", config=None):
        super().__init__(agent_id, config)
    
    def validate_input(self, input_data):
        # Implement validation
        return True
    
    def execute(self, input_data):
        # Implement main logic
        return result
```

2. Register the agent with the coordinator
3. Add to pipeline execution order

## Troubleshooting

### Common Issues

**Issue:** Import errors
**Solution:** Ensure you're running from the correct directory and Python path is set

**Issue:** Missing dependencies
**Solution:** Run `pip install -r requirements.txt`

**Issue:** Permission errors on output directories
**Solution:** Ensure write permissions for `data/`, `reports/`, and `logs/` directories

## Performance

- Typical execution time: 1-5 seconds for the complete pipeline
- Memory usage: ~50-100 MB depending on data size
- Scalable to handle thousands of data points

## Security Considerations

- Input validation on all agents
- No external network calls in default configuration
- File operations restricted to designated directories
- Logging of all operations

## Contributing

To contribute to this project:

1. Follow the existing code structure
2. Implement proper error handling
3. Add logging for important operations
4. Update documentation
5. Test thoroughly

## License

This project is provided as-is for educational and commercial use.

## Support

For issues or questions:
- Check the logs in `logs/` directory
- Review agent status using `coordinator.get_system_status()`
- Enable debug logging in configuration

## Version History

- **1.0.0** (2025-11-17): Initial release
  - Four specialized agents
  - Pipeline execution
  - Comprehensive reporting
  - YAML configuration

## Future Enhancements

- Web-based dashboard
- Real-time monitoring
- Database integration
- API endpoints
- Machine learning models
- Distributed execution
- Cloud deployment support
