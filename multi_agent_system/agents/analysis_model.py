"""Agent 2: Analysis Model - Prepares and applies analysis models to data."""

from typing import Any, Dict, List, Optional
import json
import os
from datetime import datetime
from ..core.base_agent import BaseAgent


class AnalysisModelAgent(BaseAgent):
    """Agent responsible for preparing and applying analysis models."""
    
    def __init__(self, agent_id: str = "AnalysisModel", config: Optional[Dict[str, Any]] = None):
        super().__init__(agent_id, config)
        self.model_type = config.get('model_type', 'statistical') if config else 'statistical'
        self.output_dir = config.get('output_dir', 'data') if config else 'data'
        self.analysis_results: Dict[str, Any] = {}
        
    def validate_input(self, input_data: Any) -> bool:
        """Validate input data."""
        if not input_data:
            return False
        
        if isinstance(input_data, dict):
            # Check if it has data from previous agent
            return 'data' in input_data or 'collected_data' in input_data
        
        return False
    
    def execute(self, input_data: Any) -> Dict[str, Any]:
        """Execute analysis model preparation and application."""
        self.logger.info("Starting analysis model preparation...")
        self.status = "analyzing"
        
        try:
            # Extract data from input
            data = self._extract_data(input_data)
            
            if not data:
                raise ValueError("No data available for analysis")
            
            # Prepare the model
            model_config = self._prepare_model(data)
            
            # Apply analysis
            analysis_results = self._apply_analysis(data, model_config)
            
            # Generate insights
            insights = self._generate_insights(analysis_results)
            
            # Save analysis results
            output_file = self._save_analysis(analysis_results, insights)
            
            result = {
                'status': 'success',
                'agent': self.agent_id,
                'timestamp': datetime.now().isoformat(),
                'model_type': self.model_type,
                'data_analyzed': len(data),
                'analysis_results': analysis_results,
                'insights': insights,
                'output_file': output_file,
                'model_config': model_config
            }
            
            self.analysis_results = analysis_results
            self.save_result('analysis_results', analysis_results)
            self.save_result('insights', insights)
            self.save_result('output_file', output_file)
            self.status = "completed"
            
            self.logger.info(f"Analysis completed. Generated {len(insights)} insights.")
            return result
            
        except Exception as e:
            self.logger.error(f"Error during analysis: {str(e)}")
            self.status = "error"
            raise
    
    def _extract_data(self, input_data: Dict[str, Any]) -> List[Dict[str, Any]]:
        """Extract data from input."""
        if 'data' in input_data:
            return input_data['data']
        elif 'collected_data' in input_data:
            return input_data['collected_data']
        else:
            return []
    
    def _prepare_model(self, data: List[Dict[str, Any]]) -> Dict[str, Any]:
        """Prepare the analysis model based on data characteristics."""
        self.logger.info(f"Preparing {self.model_type} model...")
        
        # Analyze data structure
        data_types = set()
        field_names = set()
        
        for item in data:
            if isinstance(item, dict):
                field_names.update(item.keys())
                for value in item.values():
                    data_types.add(type(value).__name__)
        
        model_config = {
            'model_type': self.model_type,
            'data_size': len(data),
            'field_names': list(field_names),
            'data_types': list(data_types),
            'prepared_at': datetime.now().isoformat()
        }
        
        # Add model-specific configuration
        if self.model_type == 'statistical':
            model_config['methods'] = ['mean', 'median', 'std', 'count']
        elif self.model_type == 'classification':
            model_config['methods'] = ['categorize', 'cluster', 'label']
        elif self.model_type == 'predictive':
            model_config['methods'] = ['trend', 'forecast', 'regression']
        else:
            model_config['methods'] = ['basic_stats']
        
        self.logger.info(f"Model prepared with {len(model_config['methods'])} methods")
        return model_config
    
    def _apply_analysis(self, data: List[Dict[str, Any]], model_config: Dict[str, Any]) -> Dict[str, Any]:
        """Apply analysis to the data."""
        self.logger.info("Applying analysis model...")
        
        results = {
            'model_type': model_config['model_type'],
            'data_count': len(data),
            'timestamp': datetime.now().isoformat()
        }
        
        # Apply different analysis based on model type
        if model_config['model_type'] == 'statistical':
            results['statistics'] = self._statistical_analysis(data)
        elif model_config['model_type'] == 'classification':
            results['classification'] = self._classification_analysis(data)
        elif model_config['model_type'] == 'predictive':
            results['prediction'] = self._predictive_analysis(data)
        else:
            results['basic'] = self._basic_analysis(data)
        
        return results
    
    def _statistical_analysis(self, data: List[Dict[str, Any]]) -> Dict[str, Any]:
        """Perform statistical analysis."""
        numeric_fields = {}
        
        # Find numeric fields
        for item in data:
            if isinstance(item, dict):
                for key, value in item.items():
                    if isinstance(value, (int, float)):
                        if key not in numeric_fields:
                            numeric_fields[key] = []
                        numeric_fields[key].append(value)
        
        # Calculate statistics
        stats = {}
        for field, values in numeric_fields.items():
            if values:
                stats[field] = {
                    'count': len(values),
                    'mean': sum(values) / len(values),
                    'min': min(values),
                    'max': max(values),
                    'sum': sum(values)
                }
        
        return {
            'numeric_fields': list(numeric_fields.keys()),
            'statistics': stats,
            'total_records': len(data)
        }
    
    def _classification_analysis(self, data: List[Dict[str, Any]]) -> Dict[str, Any]:
        """Perform classification analysis."""
        categories = {}
        
        for item in data:
            if isinstance(item, dict):
                source = item.get('source', 'unknown')
                if source not in categories:
                    categories[source] = []
                categories[source].append(item)
        
        return {
            'categories': {k: len(v) for k, v in categories.items()},
            'total_categories': len(categories),
            'distribution': categories
        }
    
    def _predictive_analysis(self, data: List[Dict[str, Any]]) -> Dict[str, Any]:
        """Perform predictive analysis."""
        # Simple trend analysis
        trends = {
            'data_growth': 'stable',
            'predicted_next': len(data) + 1,
            'confidence': 0.75
        }
        
        return trends
    
    def _basic_analysis(self, data: List[Dict[str, Any]]) -> Dict[str, Any]:
        """Perform basic analysis."""
        return {
            'total_items': len(data),
            'data_types': list(set(type(item).__name__ for item in data)),
            'sample': data[:3] if len(data) > 3 else data
        }
    
    def _generate_insights(self, analysis_results: Dict[str, Any]) -> List[str]:
        """Generate insights from analysis results."""
        insights = []
        
        insights.append(f"Analyzed {analysis_results.get('data_count', 0)} data points")
        
        if 'statistics' in analysis_results:
            stats = analysis_results['statistics']
            field_count = len(stats.get('numeric_fields', []))
            insights.append(f"Found {field_count} numeric fields for statistical analysis")
        
        if 'classification' in analysis_results:
            cat_count = analysis_results['classification'].get('total_categories', 0)
            insights.append(f"Data classified into {cat_count} categories")
        
        if 'prediction' in analysis_results:
            confidence = analysis_results['prediction'].get('confidence', 0)
            insights.append(f"Predictive model confidence: {confidence:.2%}")
        
        insights.append(f"Analysis completed using {analysis_results.get('model_type', 'unknown')} model")
        
        return insights
    
    def _save_analysis(self, analysis_results: Dict[str, Any], insights: List[str]) -> str:
        """Save analysis results to file."""
        os.makedirs(self.output_dir, exist_ok=True)
        
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"analysis_results_{timestamp}.json"
        filepath = os.path.join(self.output_dir, filename)
        
        output = {
            'analysis_results': analysis_results,
            'insights': insights,
            'saved_at': datetime.now().isoformat()
        }
        
        with open(filepath, 'w') as f:
            json.dump(output, f, indent=2)
        
        self.logger.info(f"Analysis saved to {filepath}")
        return filepath
    
    def get_analysis_results(self) -> Dict[str, Any]:
        """Get the analysis results."""
        return self.analysis_results
