"""Agent 4: Report Generator - Creates comprehensive reports from processed data."""

from typing import Any, Dict, List, Optional
import json
import os
from datetime import datetime
from ..core.base_agent import BaseAgent


class ReportGeneratorAgent(BaseAgent):
    """Agent responsible for generating comprehensive reports."""
    
    def __init__(self, agent_id: str = "ReportGenerator", config: Optional[Dict[str, Any]] = None):
        super().__init__(agent_id, config)
        self.report_format = config.get('report_format', 'json') if config else 'json'
        self.output_dir = config.get('output_dir', 'reports') if config else 'reports'
        self.include_charts = config.get('include_charts', False) if config else False
        self.generated_reports: List[str] = []
        
    def validate_input(self, input_data: Any) -> bool:
        """Validate input data."""
        if not input_data:
            return False
        
        if isinstance(input_data, dict):
            # Should have data from previous agents
            return any(key in input_data for key in ['triggers', 'analysis_results', 'data'])
        
        return False
    
    def execute(self, input_data: Any) -> Dict[str, Any]:
        """Execute report generation."""
        self.logger.info("Starting report generation...")
        self.status = "generating"
        
        try:
            # Compile data from all previous agents
            report_data = self._compile_report_data(input_data)
            
            # Generate report sections
            sections = self._generate_sections(report_data)
            
            # Create executive summary
            summary = self._create_summary(report_data, sections)
            
            # Format report
            formatted_report = self._format_report(summary, sections, report_data)
            
            # Save report
            report_files = self._save_report(formatted_report)
            
            result = {
                'status': 'success',
                'agent': self.agent_id,
                'timestamp': datetime.now().isoformat(),
                'report_format': self.report_format,
                'sections_count': len(sections),
                'report_files': report_files,
                'summary': summary
            }
            
            self.generated_reports.extend(report_files)
            self.save_result('report_files', report_files)
            self.save_result('summary', summary)
            self.status = "completed"
            
            self.logger.info(f"Report generation completed. Generated {len(report_files)} file(s).")
            return result
            
        except Exception as e:
            self.logger.error(f"Error during report generation: {str(e)}")
            self.status = "error"
            raise
    
    def _compile_report_data(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        """Compile data from all agents for the report."""
        self.logger.info("Compiling report data...")
        
        compiled = {
            'metadata': {
                'report_generated_at': datetime.now().isoformat(),
                'report_generator': self.agent_id
            },
            'data_collection': {},
            'analysis': {},
            'automation': {},
            'raw_input': input_data
        }
        
        # Extract data collection info
        if 'data' in input_data:
            compiled['data_collection'] = {
                'data_count': len(input_data['data']) if isinstance(input_data['data'], list) else 1,
                'sources': input_data.get('sources', []),
                'collected_at': input_data.get('timestamp')
            }
        
        # Extract analysis info
        if 'analysis_results' in input_data:
            compiled['analysis'] = input_data['analysis_results']
            compiled['insights'] = input_data.get('insights', [])
        
        # Extract automation info
        if 'triggers' in input_data:
            compiled['automation'] = {
                'triggers_count': len(input_data['triggers']) if isinstance(input_data['triggers'], list) else 0,
                'triggers': input_data['triggers'],
                'triggers_scheduled': input_data.get('triggers_scheduled', 0)
            }
        
        return compiled
    
    def _generate_sections(self, report_data: Dict[str, Any]) -> List[Dict[str, Any]]:
        """Generate report sections."""
        self.logger.info("Generating report sections...")
        
        sections = []
        
        # Section 1: Executive Summary (placeholder, will be filled later)
        sections.append({
            'id': 'executive_summary',
            'title': 'Executive Summary',
            'order': 1,
            'content': {}
        })
        
        # Section 2: Data Collection Summary
        if report_data.get('data_collection'):
            sections.append({
                'id': 'data_collection',
                'title': 'Data Collection Summary',
                'order': 2,
                'content': self._create_data_collection_section(report_data['data_collection'])
            })
        
        # Section 3: Analysis Results
        if report_data.get('analysis'):
            sections.append({
                'id': 'analysis',
                'title': 'Analysis Results',
                'order': 3,
                'content': self._create_analysis_section(report_data['analysis'])
            })
        
        # Section 4: Insights and Findings
        if report_data.get('insights'):
            sections.append({
                'id': 'insights',
                'title': 'Key Insights and Findings',
                'order': 4,
                'content': self._create_insights_section(report_data['insights'])
            })
        
        # Section 5: Automation Configuration
        if report_data.get('automation'):
            sections.append({
                'id': 'automation',
                'title': 'Automation Configuration',
                'order': 5,
                'content': self._create_automation_section(report_data['automation'])
            })
        
        # Section 6: Recommendations
        sections.append({
            'id': 'recommendations',
            'title': 'Recommendations',
            'order': 6,
            'content': self._create_recommendations_section(report_data)
        })
        
        return sections
    
    def _create_data_collection_section(self, data_collection: Dict[str, Any]) -> Dict[str, Any]:
        """Create data collection section content."""
        return {
            'total_records': data_collection.get('data_count', 0),
            'sources': data_collection.get('sources', []),
            'collection_timestamp': data_collection.get('collected_at'),
            'status': 'completed'
        }
    
    def _create_analysis_section(self, analysis: Dict[str, Any]) -> Dict[str, Any]:
        """Create analysis section content."""
        content = {
            'model_type': analysis.get('model_type', 'unknown'),
            'records_analyzed': analysis.get('data_count', 0),
            'analysis_timestamp': analysis.get('timestamp')
        }
        
        # Add specific analysis results
        if 'statistics' in analysis:
            content['statistical_analysis'] = analysis['statistics']
        
        if 'classification' in analysis:
            content['classification_results'] = analysis['classification']
        
        if 'prediction' in analysis:
            content['predictive_results'] = analysis['prediction']
        
        return content
    
    def _create_insights_section(self, insights: List[str]) -> Dict[str, Any]:
        """Create insights section content."""
        return {
            'total_insights': len(insights),
            'insights': insights,
            'priority_insights': insights[:3] if len(insights) > 3 else insights
        }
    
    def _create_automation_section(self, automation: Dict[str, Any]) -> Dict[str, Any]:
        """Create automation section content."""
        triggers = automation.get('triggers', [])
        
        trigger_summary = {
            'total_triggers': len(triggers),
            'active_triggers': sum(1 for t in triggers if t.get('enabled', False)),
            'trigger_types': {}
        }
        
        # Count trigger types
        for trigger in triggers:
            trigger_type = trigger.get('type', 'unknown')
            trigger_summary['trigger_types'][trigger_type] = \
                trigger_summary['trigger_types'].get(trigger_type, 0) + 1
        
        return {
            'summary': trigger_summary,
            'triggers': triggers
        }
    
    def _create_recommendations_section(self, report_data: Dict[str, Any]) -> Dict[str, Any]:
        """Create recommendations section content."""
        recommendations = []
        
        # Data-based recommendations
        data_count = report_data.get('data_collection', {}).get('data_count', 0)
        if data_count > 0:
            recommendations.append({
                'category': 'Data Collection',
                'recommendation': f'Continue monitoring data sources. Current dataset contains {data_count} records.',
                'priority': 'medium'
            })
        
        # Analysis-based recommendations
        if report_data.get('insights'):
            insight_count = len(report_data['insights'])
            recommendations.append({
                'category': 'Analysis',
                'recommendation': f'Review {insight_count} generated insights for actionable items.',
                'priority': 'high'
            })
        
        # Automation recommendations
        trigger_count = report_data.get('automation', {}).get('triggers_count', 0)
        if trigger_count > 0:
            recommendations.append({
                'category': 'Automation',
                'recommendation': f'Monitor {trigger_count} configured triggers for optimal performance.',
                'priority': 'medium'
            })
        
        # General recommendations
        recommendations.append({
            'category': 'System',
            'recommendation': 'Schedule regular system health checks and performance reviews.',
            'priority': 'low'
        })
        
        return {
            'total_recommendations': len(recommendations),
            'recommendations': recommendations
        }
    
    def _create_summary(self, report_data: Dict[str, Any], sections: List[Dict[str, Any]]) -> Dict[str, Any]:
        """Create executive summary."""
        self.logger.info("Creating executive summary...")
        
        summary = {
            'report_title': 'Multi-Agent System Execution Report',
            'generated_at': datetime.now().isoformat(),
            'total_sections': len(sections),
            'key_metrics': {}
        }
        
        # Compile key metrics
        if report_data.get('data_collection'):
            summary['key_metrics']['data_collected'] = \
                report_data['data_collection'].get('data_count', 0)
        
        if report_data.get('insights'):
            summary['key_metrics']['insights_generated'] = len(report_data['insights'])
        
        if report_data.get('automation'):
            summary['key_metrics']['triggers_configured'] = \
                report_data['automation'].get('triggers_count', 0)
        
        # Overall status
        summary['overall_status'] = 'success'
        summary['completion_rate'] = '100%'
        
        return summary
    
    def _format_report(
        self,
        summary: Dict[str, Any],
        sections: List[Dict[str, Any]],
        report_data: Dict[str, Any]
    ) -> Dict[str, Any]:
        """Format the complete report."""
        self.logger.info(f"Formatting report in {self.report_format} format...")
        
        # Update executive summary section
        for section in sections:
            if section['id'] == 'executive_summary':
                section['content'] = summary
                break
        
        formatted_report = {
            'report_metadata': {
                'title': summary['report_title'],
                'generated_at': summary['generated_at'],
                'format': self.report_format,
                'generator': self.agent_id
            },
            'executive_summary': summary,
            'sections': sorted(sections, key=lambda x: x['order']),
            'appendix': {
                'raw_data': report_data.get('raw_input', {})
            }
        }
        
        return formatted_report
    
    def _save_report(self, report: Dict[str, Any]) -> List[str]:
        """Save report to file(s)."""
        os.makedirs(self.output_dir, exist_ok=True)
        
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        saved_files = []
        
        # Save JSON report
        json_filename = f"report_{timestamp}.json"
        json_filepath = os.path.join(self.output_dir, json_filename)
        
        with open(json_filepath, 'w') as f:
            json.dump(report, f, indent=2)
        
        saved_files.append(json_filepath)
        self.logger.info(f"JSON report saved to {json_filepath}")
        
        # Save text summary
        txt_filename = f"report_summary_{timestamp}.txt"
        txt_filepath = os.path.join(self.output_dir, txt_filename)
        
        with open(txt_filepath, 'w') as f:
            f.write(self._generate_text_summary(report))
        
        saved_files.append(txt_filepath)
        self.logger.info(f"Text summary saved to {txt_filepath}")
        
        return saved_files
    
    def _generate_text_summary(self, report: Dict[str, Any]) -> str:
        """Generate a text summary of the report."""
        lines = []
        
        # Header
        lines.append("=" * 80)
        lines.append(report['report_metadata']['title'].center(80))
        lines.append("=" * 80)
        lines.append(f"\nGenerated: {report['report_metadata']['generated_at']}\n")
        
        # Executive Summary
        summary = report['executive_summary']
        lines.append("\nEXECUTIVE SUMMARY")
        lines.append("-" * 80)
        lines.append(f"Overall Status: {summary['overall_status']}")
        lines.append(f"Completion Rate: {summary['completion_rate']}")
        lines.append("\nKey Metrics:")
        for metric, value in summary.get('key_metrics', {}).items():
            lines.append(f"  - {metric.replace('_', ' ').title()}: {value}")
        
        # Sections
        for section in report['sections']:
            if section['id'] != 'executive_summary':
                lines.append(f"\n\n{section['title'].upper()}")
                lines.append("-" * 80)
                lines.append(json.dumps(section['content'], indent=2))
        
        lines.append("\n" + "=" * 80)
        lines.append("End of Report")
        lines.append("=" * 80)
        
        return "\n".join(lines)
    
    def get_generated_reports(self) -> List[str]:
        """Get list of generated report files."""
        return self.generated_reports
