"""Agent 1: Data Collector - Gathers raw data from various sources."""

from typing import Any, Dict, List, Optional
import json
import os
from datetime import datetime
from ..core.base_agent import BaseAgent


class DataCollectorAgent(BaseAgent):
    """Agent responsible for gathering raw data from various sources."""
    
    def __init__(self, agent_id: str = "DataCollector", config: Optional[Dict[str, Any]] = None):
        super().__init__(agent_id, config)
        self.data_sources = config.get('data_sources', []) if config else []
        self.output_dir = config.get('output_dir', 'data') if config else 'data'
        self.collected_data: List[Dict[str, Any]] = []
        
    def validate_input(self, input_data: Any) -> bool:
        """Validate input data."""
        if input_data is None:
            return True  # Can start with no input
        
        if isinstance(input_data, dict):
            return 'sources' in input_data or 'query' in input_data
        
        return False
    
    def execute(self, input_data: Any = None) -> Dict[str, Any]:
        """Execute data collection."""
        self.logger.info("Starting data collection...")
        self.status = "collecting"
        
        try:
            # Parse input
            sources = []
            query_params = {}
            
            if input_data and isinstance(input_data, dict):
                sources = input_data.get('sources', self.data_sources)
                query_params = input_data.get('query', {})
            else:
                sources = self.data_sources
            
            # Collect data from sources
            collected = []
            for source in sources:
                data = self._collect_from_source(source, query_params)
                collected.extend(data)
            
            self.collected_data = collected
            
            # Save collected data
            output_file = self._save_data(collected)
            
            result = {
                'status': 'success',
                'agent': self.agent_id,
                'timestamp': datetime.now().isoformat(),
                'data_count': len(collected),
                'data': collected,
                'output_file': output_file,
                'sources': sources
            }
            
            self.save_result('collected_data', collected)
            self.save_result('output_file', output_file)
            self.status = "completed"
            
            self.logger.info(f"Data collection completed. Collected {len(collected)} items.")
            return result
            
        except Exception as e:
            self.logger.error(f"Error during data collection: {str(e)}")
            self.status = "error"
            raise
    
    def _collect_from_source(self, source: str, query_params: Dict[str, Any]) -> List[Dict[str, Any]]:
        """Collect data from a specific source."""
        self.logger.info(f"Collecting from source: {source}")
        
        # Simulate data collection based on source type
        if source == "database":
            return self._collect_from_database(query_params)
        elif source == "api":
            return self._collect_from_api(query_params)
        elif source == "file":
            return self._collect_from_file(query_params)
        elif source == "sensor":
            return self._collect_from_sensor(query_params)
        else:
            # Default: generate sample data
            return self._generate_sample_data(source, query_params)
    
    def _collect_from_database(self, query_params: Dict[str, Any]) -> List[Dict[str, Any]]:
        """Simulate database data collection."""
        # In a real implementation, this would connect to a database
        return [
            {
                'source': 'database',
                'id': i,
                'value': f"db_record_{i}",
                'timestamp': datetime.now().isoformat(),
                'metadata': query_params
            }
            for i in range(query_params.get('limit', 10))
        ]
    
    def _collect_from_api(self, query_params: Dict[str, Any]) -> List[Dict[str, Any]]:
        """Simulate API data collection."""
        # In a real implementation, this would make HTTP requests
        return [
            {
                'source': 'api',
                'id': i,
                'endpoint': query_params.get('endpoint', '/data'),
                'response': f"api_data_{i}",
                'timestamp': datetime.now().isoformat()
            }
            for i in range(query_params.get('limit', 5))
        ]
    
    def _collect_from_file(self, query_params: Dict[str, Any]) -> List[Dict[str, Any]]:
        """Collect data from files."""
        filepath = query_params.get('filepath')
        if filepath and os.path.exists(filepath):
            try:
                with open(filepath, 'r') as f:
                    data = json.load(f)
                    if isinstance(data, list):
                        return data
                    else:
                        return [data]
            except Exception as e:
                self.logger.warning(f"Error reading file {filepath}: {str(e)}")
        
        return []
    
    def _collect_from_sensor(self, query_params: Dict[str, Any]) -> List[Dict[str, Any]]:
        """Simulate sensor data collection."""
        import random
        return [
            {
                'source': 'sensor',
                'sensor_id': query_params.get('sensor_id', 'sensor_001'),
                'reading': random.uniform(20.0, 30.0),
                'unit': 'celsius',
                'timestamp': datetime.now().isoformat()
            }
            for _ in range(query_params.get('samples', 5))
        ]
    
    def _generate_sample_data(self, source: str, query_params: Dict[str, Any]) -> List[Dict[str, Any]]:
        """Generate sample data for demonstration."""
        return [
            {
                'source': source,
                'id': i,
                'data': f"sample_data_{i}",
                'timestamp': datetime.now().isoformat(),
                'params': query_params
            }
            for i in range(query_params.get('count', 5))
        ]
    
    def _save_data(self, data: List[Dict[str, Any]]) -> str:
        """Save collected data to file."""
        os.makedirs(self.output_dir, exist_ok=True)
        
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"collected_data_{timestamp}.json"
        filepath = os.path.join(self.output_dir, filename)
        
        with open(filepath, 'w') as f:
            json.dump(data, f, indent=2)
        
        self.logger.info(f"Data saved to {filepath}")
        return filepath
    
    def get_collected_data(self) -> List[Dict[str, Any]]:
        """Get the collected data."""
        return self.collected_data
