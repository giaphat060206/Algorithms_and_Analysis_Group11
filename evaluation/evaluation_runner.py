"""
Evaluation runner - orchestrates comprehensive testing
"""

import random
import time
from typing import List, Dict, Any, Optional
import sys
import os
import importlib.util
import json
import traceback

# Auto-clear results folder before evaluation
def clear_results_folder():
    results_dir = os.path.join(os.path.dirname(__file__), 'results')
    if os.path.exists(results_dir):
        for filename in os.listdir(results_dir):
            file_path = os.path.join(results_dir, filename)
            try:
                if os.path.isfile(file_path):
                    os.remove(file_path)
            except Exception as e:
                print(f"Warning: Could not delete {file_path}: {e}")

# Add parent directory to path so we can import project modules
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from performance_tester import PerformanceTester
from query.test_cases import TestCases


class SimpleTestScenarios:
    """Simple wrapper around TestCases to provide scenario generation methods."""
    
    def __init__(self, test_cases):
        """Initialize with TestCases instance."""
        self.test_cases = test_cases
    
    def get_complexity_analysis_scenarios(self):
        """Get scenarios for complexity analysis."""
        return self.test_cases.get_all_scenarios()
    
    def generate_comprehensive_test_scenarios(self):
        """Generate comprehensive test scenarios."""
        return self.test_cases.get_all_scenarios()
    
    def get_scalability_test_scenarios(self):
        """Get scenarios for scalability testing."""
        return self.test_cases.get_large_graph_tests()


class EvaluationRunner:
    """
    Orchestrates comprehensive evaluation of the pathfinding system.

    Provides complete testing framework that:
    - Uses test scenarios to generate graphs and queries
    - Runs performance benchmarks
    - Generates detailed evaluation reports
    - Supports different evaluation modes (basic, comprehensive, scalability)
    """


    def __init__(self):
        """Initialize evaluation runner"""
        clear_results_folder()  # Auto-clear results before each run
        self.test_cases = TestCases()
        # Create a simple TestScenarios wrapper using TestCases methods
        self.test_scenarios = SimpleTestScenarios(self.test_cases)
        # Cache comprehensive scenarios for efficiency
        self._comprehensive_scenarios_cache = None
        self._scalability_scenarios_cache = None

    def run_scenario_test(self, scenario_name: str, graph_generator=None, pathfinder_class=None) -> Dict[str, Any]:
        """
        Run a specific test scenario.

        Args:
            scenario_name: Name of the scenario to run (e.g., 'small_basic', 'medium_standard')
            graph_generator: GraphGenerator class (optional, for when implemented)
            pathfinder_class: PathFinder class (optional, for when implemented)

        Returns:
            Dictionary with test results
        """
        # Find the scenario
        scenario = self._find_scenario(scenario_name)
        if not scenario:
            return {'error': f'Scenario {scenario_name} not found'}

        print(f"Running scenario: {scenario_name}")
        num_nodes = scenario.get('num_nodes', scenario.get('graph_size', 100))
        edges_per_node = scenario.get('edges_per_node', 5)
        num_queries = scenario.get('num_queries', 10)
        print(f"Graph: {num_nodes} nodes, {edges_per_node} edges/node")
        print(f"Queries: {num_queries} tests")

        results = {
            'scenario_name': scenario_name,
            'scenario_config': scenario,
            'status': 'setup_only',  # Will change when components are implemented
            'message': 'Components not yet implemented - showing test framework'
        }

        # If we have the components, run actual tests
        if graph_generator and pathfinder_class:
            try:
                results.update(self._run_actual_scenario(scenario, graph_generator, pathfinder_class))
                results['status'] = 'completed'
            except Exception as e:
                results['status'] = 'error'
                results['error'] = str(e)
        else:
            # Generate mock results for demonstration
            results.update(self._generate_mock_results(scenario))

        return results

    def run_all_scenarios(self, graph_generator=None, pathfinder_class=None) -> Dict[str, Any]:
        """
        Run all available test scenarios.

        Args:
            graph_generator: GraphGenerator class (optional)
            pathfinder_class: PathFinder class (optional)

        Returns:
            Dictionary with results from all scenarios
        """
        all_scenarios = []
        all_scenarios.extend(self.test_cases.get_small_graph_tests())
        all_scenarios.extend(self.test_cases.get_medium_graph_tests())
        all_scenarios.extend(self.test_cases.get_large_graph_tests())
        all_scenarios.extend(self.test_cases.get_constraint_tests())
        all_scenarios.extend(self.test_cases.get_hourly_variation_tests())

        # Add comprehensive scenarios (limit to avoid too many)
        comprehensive_scenarios = self.test_scenarios.generate_comprehensive_test_scenarios()
        # Sample a subset to avoid running thousands of scenarios
        if len(comprehensive_scenarios) > 20:
            comprehensive_scenarios = random.sample(comprehensive_scenarios, 20)
        all_scenarios.extend(comprehensive_scenarios)

        results = {
            'total_scenarios': len(all_scenarios),
            'scenarios': [],
            'summary': {}
        }

        for scenario in all_scenarios:
            scenario_result = self.run_scenario_test(scenario['name'], graph_generator, pathfinder_class)
            results['scenarios'].append(scenario_result)

        # Generate summary
        results['summary'] = self._generate_summary(results['scenarios'])

        return results

    def run_performance_comparison(self, scenarios: List[str] = None) -> Dict[str, Any]:
        """
        Run performance comparison across multiple scenarios.

        Args:
            scenarios: List of scenario names to compare (optional, uses all if None)

        Returns:
            Comparison results
        """
        if scenarios is None:
            scenarios = ['small_basic', 'medium_standard', 'large_5000_standard']

        results = []
        for scenario_name in scenarios:
            result = self.run_scenario_test(scenario_name)
            results.append(result)

        return {
            'comparison_type': 'performance_benchmark',
            'scenarios_compared': scenarios,
            'results': results,
            'recommendations': self._generate_recommendations(results)
        }

    def run_full_evaluation(self, graph_generator=None, pathfinder_class=None) -> Dict[str, Any]:
        """
        Orchestrate all benchmarks - comprehensive evaluation.

        Args:
            graph_generator: GraphGenerator class (optional)
            pathfinder_class: PathFinder class (optional)

        Returns:
            Complete evaluation results
        """
        print("Starting Full Evaluation...")
        print("=" * 50)

        results = {
            'evaluation_type': 'full_evaluation',
            'timestamp': time.time(),
            'sections': {}
        }

        # Run complexity analysis
        print("Running complexity analysis...")
        complexity_results = self.run_complexity_analysis(graph_generator, pathfinder_class)
        results['sections']['complexity_analysis'] = complexity_results

        # Run scalability tests
        print("Running scalability tests...")
        scalability_results = self.run_scalability_tests(graph_generator, pathfinder_class)
        results['sections']['scalability_tests'] = scalability_results

        # Run comprehensive scenario tests
        print("Running comprehensive scenario tests...")
        scenario_results = self.run_all_scenarios(graph_generator, pathfinder_class)
        results['sections']['scenario_tests'] = scenario_results

        # Compile final results
        print("Compiling results...")
        compiled_results = self.compile_results(results)
        results['compiled_results'] = compiled_results

        print("Full evaluation completed!")
        return results

    def run_complexity_analysis(self, graph_generator=None, pathfinder_class=None) -> Dict[str, Any]:
        """
        Run tests on different graph sizes for complexity analysis.

        Args:
            graph_generator: GraphGenerator class (optional)
            pathfinder_class: PathFinder class (optional)

        Returns:
            Complexity analysis results
        """
        print("Running Complexity Analysis...")
        scenarios = self.test_scenarios.get_complexity_analysis_scenarios()

        results = {
            'analysis_type': 'complexity_analysis',
            'graph_sizes': [100, 1000, 5000, 10000],
            'scenarios': []
        }

        for scenario in scenarios:
            print(f"  Testing {scenario['name']}...")
            scenario_result = self.run_scenario_test(scenario['name'], graph_generator, pathfinder_class)
            results['scenarios'].append(scenario_result)

        # Analyze complexity trends
        results['complexity_trends'] = self._analyze_complexity_trends(results['scenarios'])

        return results

    def run_scalability_tests(self, graph_generator=None, pathfinder_class=None) -> Dict[str, Any]:
        """
        Test with 100, 1000, 5000, 10000 nodes for scalability analysis.

        Args:
            graph_generator: GraphGenerator class (optional)
            pathfinder_class: PathFinder class (optional)

        Returns:
            Scalability test results
        """
        print("Running Scalability Tests...")
        scenarios = self.test_scenarios.get_scalability_test_scenarios()

        results = {
            'test_type': 'scalability_tests',
            'graph_sizes': [100, 1000, 5000, 10000],
            'scenarios': []
        }

        for scenario in scenarios:
            print(f"  Testing {scenario['name']}...")
            scenario_result = self.run_scenario_test(scenario['name'], graph_generator, pathfinder_class)
            results['scenarios'].append(scenario_result)

        # Analyze scalability
        results['scalability_analysis'] = self._analyze_scalability(results['scenarios'])

        return results

    def compile_results(self, evaluation_results: Dict[str, Any]) -> Dict[str, Any]:
        """
        Collect metrics into structured output.

        Args:
            evaluation_results: Results from run_full_evaluation

        Returns:
            Compiled metrics and analysis
        """
        print("Compiling Evaluation Results...")

        compiled = {
            'summary': {
                'total_scenarios_run': 0,
                'total_queries_executed': 0,
                'average_performance': 0,
                'total_memory_usage': 0,
                'scalability_assessment': 'Unknown'
            },
            'performance_metrics': {
                'by_graph_size': {},
                'by_query_type': {},
                'by_hour_period': {}
            },
            'complexity_analysis': {},
            'recommendations': []
        }

        all_scenarios = []

        # Collect scenarios from all sections
        for section_name, section_results in evaluation_results.get('sections', {}).items():
            if 'scenarios' in section_results:
                all_scenarios.extend(section_results['scenarios'])

        if not all_scenarios:
            compiled['summary']['note'] = 'No scenarios were executed'
            return compiled

        # Calculate summary statistics
        completed_scenarios = [s for s in all_scenarios if s.get('status') == 'completed']
        compiled['summary']['total_scenarios_run'] = len(completed_scenarios)

        total_queries = sum(s.get('num_queries', 0) for s in completed_scenarios)
        compiled['summary']['total_queries_executed'] = total_queries

        if completed_scenarios:
            avg_performance = sum(s.get('average_time', 0) for s in completed_scenarios) / len(completed_scenarios)
            compiled['summary']['average_performance'] = avg_performance

            total_memory = sum(s.get('memory_usage', 0) for s in completed_scenarios)
            compiled['summary']['total_memory_usage'] = total_memory

        # Analyze by graph size
        graph_sizes = [100, 1000, 5000, 10000]
        for size in graph_sizes:
            size_scenarios = [s for s in completed_scenarios if str(size) in s.get('scenario_name', '')]
            if size_scenarios:
                avg_time = sum(s.get('average_time', 0) for s in size_scenarios) / len(size_scenarios)
                compiled['performance_metrics']['by_graph_size'][size] = {
                    'average_time': avg_time,
                    'scenario_count': len(size_scenarios)
                }

        # Analyze complexity trends
        if 'complexity_analysis' in evaluation_results.get('sections', {}):
            complexity_section = evaluation_results['sections']['complexity_analysis']
            compiled['complexity_analysis'] = complexity_section.get('complexity_trends', {})

        # Group scenarios by graph size using unambiguous field matching
        graph_sizes = [100, 1000, 5000, 10000]
        for size in graph_sizes:
            size_scenarios = [s for s in completed_scenarios 
                            if s.get('num_nodes') == size or 
                               s.get('graph_size') == size or
                               (isinstance(s.get('scenario_name'), str) and f'_{size}' in s.get('scenario_name', ''))]
            if size_scenarios:
                avg_time = sum(s.get('average_time', 0) for s in size_scenarios) / len(size_scenarios)
                compiled['performance_metrics']['by_graph_size'][size] = {
                    'average_time': avg_time,
                    'scenario_count': len(size_scenarios)
                }

        # Assess scalability
        if len(graph_sizes) >= 2 and all(size in compiled['performance_metrics']['by_graph_size'] for size in [100, 10000]):
            small_perf = compiled['performance_metrics']['by_graph_size'][100]['average_time']
            large_perf = compiled['performance_metrics']['by_graph_size'][10000]['average_time']
            if large_perf > small_perf * 10:
                compiled['summary']['scalability_assessment'] = 'Poor'
            elif large_perf > small_perf * 5:
                compiled['summary']['scalability_assessment'] = 'Moderate'
            else:
                compiled['summary']['scalability_assessment'] = 'Good'

        return compiled

    def generate_evaluation_report(self, results: Dict[str, Any]) -> str:
        """
        Generate a comprehensive evaluation report.

        Args:
            results: Results from run_all_scenarios or other test methods

        Returns:
            Formatted report string
        """
        report_lines = []
        report_lines.append("=" * 60)
        report_lines.append("COMPREHENSIVE EVALUATION REPORT")
        report_lines.append("=" * 60)
        report_lines.append("")

        if 'total_scenarios' in results:
            report_lines.append(f"Total Scenarios Tested: {results['total_scenarios']}")
            completed = sum(1 for s in results['scenarios'] if s.get('status') == 'completed')
            report_lines.append(f"Successfully Completed: {completed}")
            report_lines.append("")

        if 'scenarios' in results:
            report_lines.append("SCENARIO RESULTS:")
            report_lines.append("-" * 40)
            for scenario in results['scenarios']:
                status = scenario.get('status', 'unknown')
                name = scenario.get('scenario_name', 'unknown')
                status_icon = "✓" if status == 'completed' else "✗" if status == 'error' else "○"
                report_lines.append(f"{status_icon} {name}: {status}")

                if 'average_time' in scenario:
                    report_lines.append(f"   Avg Time: {scenario['average_time']:.2f} ms")
                if 'memory_usage' in scenario:
                    report_lines.append(f"   Memory: {scenario['memory_usage']:.2f} MB")
            report_lines.append("")

        if 'summary' in results and results['summary']:
            report_lines.append("PERFORMANCE SUMMARY:")
            report_lines.append("-" * 40)
            summary = results['summary']
            if 'avg_performance' in summary:
                report_lines.append(f"Average Performance: {summary['avg_performance']:.2f} ms/query")
            if 'total_memory' in summary:
                report_lines.append(f"Total Memory Usage: {summary['total_memory']:.2f} MB")
            if 'scalability_trend' in summary:
                report_lines.append(f"Scalability: {summary['scalability_trend']}")
            report_lines.append("")

        if 'recommendations' in results:
            report_lines.append("RECOMMENDATIONS:")
            report_lines.append("-" * 40)
            for rec in results['recommendations']:
                report_lines.append(f"• {rec}")
            report_lines.append("")

        report_lines.append("=" * 60)
        report_lines.append("Report generated by EvaluationRunner")
        report_lines.append("=" * 60)

        return "\n".join(report_lines)

    def _find_scenario(self, scenario_name: str) -> Optional[Dict[str, Any]]:
        """Find a scenario by name across all test types."""
        # First try the old TestCases
        all_scenarios = []
        all_scenarios.extend(self.test_cases.get_small_graph_tests())
        all_scenarios.extend(self.test_cases.get_medium_graph_tests())
        all_scenarios.extend(self.test_cases.get_large_graph_tests())
        all_scenarios.extend(self.test_cases.get_constraint_tests())
        all_scenarios.extend(self.test_cases.get_hourly_variation_tests())

        for scenario in all_scenarios:
            if scenario['name'] == scenario_name:
                return scenario

        # Use cached comprehensive scenarios to avoid regenerating on every lookup
        if self._comprehensive_scenarios_cache is None:
            self._comprehensive_scenarios_cache = self.test_scenarios.generate_comprehensive_test_scenarios()
        
        for scenario in self._comprehensive_scenarios_cache:
            if scenario['name'] == scenario_name:
                return scenario

        # Use cached scalability scenarios
        if self._scalability_scenarios_cache is None:
            self._scalability_scenarios_cache = self.test_scenarios.get_scalability_test_scenarios()
        
        for scenario in self._scalability_scenarios_cache:
            if scenario['name'] == scenario_name:
                return scenario

        return None

    def _run_actual_scenario(self, scenario: Dict[str, Any], graph_generator, pathfinder_class) -> Dict[str, Any]:
        """Run actual performance tests with implemented components."""
        # Handle both num_nodes and graph_size field names for schema compatibility
        num_nodes = scenario.get('num_nodes', scenario.get('graph_size', 100))
        edges_per_node = scenario.get('edges_per_node', 5)
        
        # Generate graph with keyword arguments (GraphGenerator API uses edge_removal_prob/highway_prob)
        graph = graph_generator.generate_graph(
            num_nodes=num_nodes,
            edges_per_node=edges_per_node
        )

        # Create pathfinder
        pathfinder = pathfinder_class(graph)

        # Generate queries based on scenario
        queries = self._generate_queries_for_scenario(scenario, graph)

        # Run performance tests
        results = PerformanceTester.run_scenario_benchmark(pathfinder, queries)

        # Add memory usage
        results['memory_usage'] = PerformanceTester.measure_memory_usage(graph)

        return results

    def _generate_queries_for_scenario(self, scenario: Dict[str, Any], graph) -> List:
        """Generate queries based on scenario configuration."""
        queries = []
        num_nodes = scenario.get('graph_size', scenario.get('num_nodes', 100))
        num_queries = scenario.get('num_queries', 10)
        query_type = scenario.get('query_type', 'simple')
        constraints = scenario.get('constraints', {})
        hour = scenario.get('hour', 9)
        path_length_range = scenario.get('path_length_range', (1, 50))

        for i in range(num_queries):
            # Generate source and destination with distance constraints
            min_dist, max_dist = path_length_range
            source = random.randint(0, num_nodes - 1)
            destination = random.randint(0, num_nodes - 1)

            # Ensure minimum distance if specified
            attempts = 0
            while attempts < 10:
                # For simplicity, just ensure source != destination
                if destination != source:
                    break
                destination = random.randint(0, num_nodes - 1)
                attempts += 1

            # Create query based on type
            if query_type == 'simple':
                query = self._create_simple_query(source, destination, hour)
            elif query_type == 'avoid_nodes':
                avoid_count = constraints.get('avoid_nodes', 1)
                query = self._create_avoid_nodes_query(source, destination, num_nodes, avoid_count, hour)
            elif query_type == 'avoid_edges':
                avoid_count = constraints.get('avoid_edges', 1)
                query = self._create_avoid_edges_query(source, destination, num_nodes, avoid_count, hour)
            elif query_type == 'combined_constraints':
                avoid_nodes = constraints.get('avoid_nodes', 1)
                avoid_edges = constraints.get('avoid_edges', 1)
                query = self._create_combined_constraints_query(source, destination, num_nodes, avoid_nodes, avoid_edges, hour)
            elif query_type == 'hourly_variation':
                query = self._create_hourly_query(source, destination, hour)
            else:
                query = self._create_simple_query(source, destination, hour)

            queries.append(query)

        return queries

    def _create_simple_query(self, source: int, destination: int, hour: int = 9):
        """Create a simple query (when Query class is implemented)."""
        # For now, return a dict - will be converted to Query object when implemented
        return {
            'source': source,
            'destination': destination,
            'hour': hour,
            'avoid_nodes': None,
            'avoid_edges': None
        }

    def _create_constrained_query(self, source: int, destination: int, num_nodes: int, hour: int = 9):
        """Create a query with constraints."""
        avoid_nodes = set(random.sample(range(num_nodes), min(3, num_nodes // 10)))
        return {
            'source': source,
            'destination': destination,
            'hour': hour,
            'avoid_nodes': avoid_nodes,
            'avoid_edges': None
        }

    def _create_hourly_query(self, source: int, destination: int, hour: int = 9):
        """Create a query for a specific hour."""
        return {
            'source': source,
            'destination': destination,
            'hour': hour,
            'avoid_nodes': None,
            'avoid_edges': None
        }

    def _create_avoid_nodes_query(self, source: int, destination: int, num_nodes: int, avoid_count: int = 1, hour: int = 9):
        """Create a query that avoids specific nodes."""
        avoid_nodes = set(random.sample(range(num_nodes), min(avoid_count, num_nodes // 10)))
        return {
            'source': source,
            'destination': destination,
            'hour': hour,
            'avoid_nodes': avoid_nodes,
            'avoid_edges': None
        }

    def _create_avoid_edges_query(self, source: int, destination: int, num_nodes: int, avoid_count: int = 1, hour: int = 9):
        """Create a query that avoids specific edges."""
        # For simplicity, just avoid some random edges
        avoid_edges = set()
        for _ in range(min(avoid_count, 5)):
            from_node = random.randint(0, num_nodes - 1)
            to_node = random.randint(0, num_nodes - 1)
            if from_node != to_node:
                avoid_edges.add((from_node, to_node))
        return {
            'source': source,
            'destination': destination,
            'hour': hour,
            'avoid_nodes': None,
            'avoid_edges': avoid_edges
        }

    def _create_combined_constraints_query(self, source: int, destination: int, num_nodes: int, avoid_nodes_count: int = 1, avoid_edges_count: int = 1, hour: int = 9):
        """Create a query with both node and edge constraints."""
        avoid_nodes = set(random.sample(range(num_nodes), min(avoid_nodes_count, num_nodes // 10)))
        avoid_edges = set()
        for _ in range(min(avoid_edges_count, 5)):
            from_node = random.randint(0, num_nodes - 1)
            to_node = random.randint(0, num_nodes - 1)
            if from_node != to_node:
                avoid_edges.add((from_node, to_node))
        return {
            'source': source,
            'destination': destination,
            'hour': hour,
            'avoid_nodes': avoid_nodes,
            'avoid_edges': avoid_edges
        }

    def _generate_mock_results(self, scenario: Dict[str, Any]) -> Dict[str, Any]:
        """Generate mock results for demonstration when components aren't implemented."""
        num_nodes = scenario.get('num_nodes', scenario.get('graph_size', 100))
        num_queries = scenario.get('num_queries', 10)
        base_time = num_nodes * 0.01  # Rough scaling

        # Generate mock timing data
        individual_times = []
        for _ in range(num_queries):
            # Add some variance
            variance = random.uniform(-0.5, 0.5) * base_time
            time_ms = max(0.1, base_time + variance)
            individual_times.append(time_ms)

        total_time = sum(individual_times)
        average_time = total_time / num_queries
        min_time = min(individual_times)
        max_time = max(individual_times)

        # Mock memory usage (rough estimate)
        edges_per_node = scenario.get('edges_per_node', 5)
        memory_mb = num_nodes * edges_per_node * 0.0001

        return {
            'individual_times': individual_times,
            'total_time': total_time,
            'average_time': average_time,
            'min_time': min_time,
            'max_time': max_time,
            'num_queries': num_queries,
            'memory_usage': memory_mb,
            'note': 'Mock results - actual components not yet implemented'
        }

    def _generate_summary(self, scenario_results: List[Dict[str, Any]]) -> Dict[str, Any]:
        """Generate summary statistics from scenario results."""
        completed_scenarios = [r for r in scenario_results if r.get('status') == 'completed']

        if not completed_scenarios:
            return {'note': 'No completed scenarios to summarize'}

        total_scenarios = len(completed_scenarios)
        avg_performance = sum(r.get('average_time', 0) for r in completed_scenarios) / total_scenarios
        total_memory = sum(r.get('memory_usage', 0) for r in completed_scenarios)

        # Simple scalability analysis
        scalability_trend = "Unknown"
        if total_scenarios >= 3:
            small_times = [r['average_time'] for r in completed_scenarios if 'small' in r['scenario_name']]
            large_times = [r['average_time'] for r in completed_scenarios if 'large' in r['scenario_name']]

            if small_times and large_times:
                small_avg = sum(small_times) / len(small_times)
                large_avg = sum(large_times) / len(large_times)
                if large_avg > small_avg * 10:  # Rough heuristic
                    scalability_trend = "Poor - performance degrades significantly with size"
                elif large_avg > small_avg * 5:
                    scalability_trend = "Moderate - acceptable scaling"
                else:
                    scalability_trend = "Good - scales well with graph size"

        return {
            'total_completed_scenarios': total_scenarios,
            'avg_performance': avg_performance,
            'total_memory': total_memory,
            'scalability_trend': scalability_trend
        }

    def _generate_recommendations(self, results: List[Dict[str, Any]]) -> List[str]:
        """Generate recommendations based on test results."""
        recommendations = []

        completed_results = [r for r in results if r.get('status') == 'completed']

        if not completed_results:
            recommendations.append("Implement core components (Graph, PathFinder, Query) to run actual tests")
            return recommendations

        # Analyze performance
        avg_times = [r.get('average_time', 0) for r in completed_results]
        if avg_times and max(avg_times) > 1000:  # Over 1 second
            recommendations.append("Consider optimizing algorithm for large graphs - queries taking over 1 second")

        # Analyze memory
        memory_usage = [r.get('memory_usage', 0) for r in completed_results]
        if memory_usage and max(memory_usage) > 100:  # Over 100MB
            recommendations.append("High memory usage detected - consider memory optimization techniques")

        # Analyze scalability
        summary = self._generate_summary(completed_results)
        if 'scalability_trend' in summary:
            trend = summary['scalability_trend']
            if 'Poor' in trend:
                recommendations.append("Poor scalability detected - review algorithm complexity and data structures")
            elif 'Moderate' in trend:
                recommendations.append("Moderate scaling - acceptable for current requirements but monitor for larger datasets")

        if not recommendations:
            recommendations.append("Performance looks good - continue monitoring as graph sizes increase")

        return recommendations

    def _analyze_complexity_trends(self, scenarios: List[Dict[str, Any]]) -> Dict[str, Any]:
        """Analyze complexity trends across different graph sizes."""
        trends = {
            'time_complexity': {},
            'space_complexity': {},
            'scalability_factor': 1.0
        }

        # Group by graph size
        size_groups = {}
        for scenario in scenarios:
            if scenario.get('status') == 'completed':
                size = None
                name = scenario.get('scenario_name', '')
                if '100_' in name:
                    size = 100
                elif '1000_' in name:
                    size = 1000
                elif '5000_' in name:
                    size = 5000
                elif '10000_' in name:
                    size = 10000

                if size:
                    if size not in size_groups:
                        size_groups[size] = []
                    size_groups[size].append(scenario)

        # Calculate trends
        sizes = sorted(size_groups.keys())
        if len(sizes) >= 2:
            base_size = sizes[0]
            base_time = sum(s.get('average_time', 0) for s in size_groups[base_size]) / len(size_groups[base_size])

            for size in sizes[1:]:
                size_time = sum(s.get('average_time', 0) for s in size_groups[size]) / len(size_groups[size])
                ratio = size_time / base_time if base_time > 0 else 0
                size_ratio = size / base_size
                trends['time_complexity'][size] = {
                    'time_ratio': ratio,
                    'size_ratio': size_ratio,
                    'complexity_estimate': 'O(n^2)' if ratio > size_ratio * size_ratio * 0.5 else 'O(n log n)' if ratio > size_ratio * 2 else 'O(n)'
                }

        return trends

    def _analyze_scalability(self, scenarios: List[Dict[str, Any]]) -> Dict[str, Any]:
        """Analyze scalability across graph sizes."""
        analysis = {
            'performance_scaling': {},
            'memory_scaling': {},
            'bottlenecks_identified': []
        }

        # Similar to complexity analysis but focused on scalability
        size_groups = {}
        for scenario in scenarios:
            if scenario.get('status') == 'completed':
                size = None
                name = scenario.get('scenario_name', '')
                if '100_' in name:
                    size = 100
                elif '1000_' in name:
                    size = 1000
                elif '5000_' in name:
                    size = 5000
                elif '10000_' in name:
                    size = 10000

                if size:
                    if size not in size_groups:
                        size_groups[size] = []
                    size_groups[size].append(scenario)

        sizes = sorted(size_groups.keys())
        if len(sizes) >= 2:
            for i in range(1, len(sizes)):
                curr_size = sizes[i]
                prev_size = sizes[i-1]

                curr_avg_time = sum(s.get('average_time', 0) for s in size_groups[curr_size]) / len(size_groups[curr_size])
                prev_avg_time = sum(s.get('average_time', 0) for s in size_groups[prev_size]) / len(size_groups[prev_size])

                scaling_factor = curr_avg_time / prev_avg_time if prev_avg_time > 0 else 0
                analysis['performance_scaling'][f'{prev_size}_to_{curr_size}'] = scaling_factor

                if scaling_factor > 5:
                    analysis['bottlenecks_identified'].append(f'Performance degradation from {prev_size} to {curr_size} nodes')

        return analysis

    def _generate_evaluation_recommendations(self, compiled_results: Dict[str, Any]) -> List[str]:
        """Generate recommendations based on compiled evaluation results."""
        recommendations = []

        summary = compiled_results.get('summary', {})

        # Performance recommendations
        avg_perf = summary.get('average_performance', 0)
        if avg_perf > 1000:  # Over 1 second
            recommendations.append("High average query time detected - consider algorithm optimization")
        elif avg_perf > 100:  # Over 100ms
            recommendations.append("Moderate query times - monitor performance for larger graphs")

        # Scalability recommendations
        scalability = summary.get('scalability_assessment', 'Unknown')
        if scalability == 'Poor':
            recommendations.append("Poor scalability - review algorithm complexity and data structures")
        elif scalability == 'Moderate':
            recommendations.append("Moderate scaling - acceptable but consider optimizations for larger datasets")

        # Memory recommendations
        total_memory = summary.get('total_memory_usage', 0)
        if total_memory > 1000:  # Over 1GB
            recommendations.append("High memory usage - implement memory optimization techniques")

        # Graph size specific recommendations
        perf_by_size = compiled_results.get('performance_metrics', {}).get('by_graph_size', {})
        if 10000 in perf_by_size and perf_by_size[10000]['average_time'] > 5000:
            recommendations.append("10,000 node graphs showing poor performance - consider parallel processing or approximation algorithms")

        if not recommendations:
            recommendations.append("Evaluation completed successfully - performance metrics look good")

        return recommendations


# Command-line interface functions (from run_evaluation.py)

def run_comprehensive_benchmarks():
    """
    Run comprehensive benchmarks as specified in the requirements.
    """
    print("Smart Path Finder - Comprehensive Evaluation")
    print("=" * 60)
    print("Running comprehensive benchmarks...")
    print()

    # Initialize evaluation runner
    runner = EvaluationRunner()

    try:
        # Run full evaluation
        start_time = time.time()
        results = runner.run_full_evaluation()
        end_time = time.time()

        total_time = end_time - start_time
        print(f"Total runtime: {total_time:.2f} seconds")
        print()

        # Generate report from run_full_evaluation results
        # Adapt results structure to what generate_evaluation_report expects
        if isinstance(results, dict) and 'sections' in results:
            sections = results.get('sections', {})
            scenario_section = sections.get('scenario_tests', {})
            scenarios = scenario_section.get('scenarios', [])
            total_scenarios = scenario_section.get('total_scenarios', len(scenarios))
            summary = results.get('compiled_results', {}).get('summary', {})
            report_data = {
                'total_scenarios': total_scenarios,
                'scenarios': scenarios,
                'summary': summary
            }
        else:
            report_data = results
        
        report = runner.generate_evaluation_report(report_data)
        print(report)

        # Save detailed results
        save_evaluation_results(results, report)

        print("\nEvaluation completed successfully!")
        print(f"Results saved to: {os.path.join(os.path.dirname(__file__), 'results')}")

    except Exception as e:
        print(f"Error during evaluation: {e}")
        import traceback
        traceback.print_exc()


def save_evaluation_results(results: Dict[str, Any], report: str):
    """
    Save evaluation results to files.

    Args:
        results: Full evaluation results
        report: Formatted report string
    """
    import json
    from datetime import datetime

    # Create results directory under evaluation/
    results_dir = os.path.join(os.path.dirname(__file__), 'results')
    os.makedirs(results_dir, exist_ok=True)

    # Prepare timestamped filenames
    ts = datetime.utcnow().strftime('%Y%m%dT%H%M%SZ')
    json_path = os.path.join(results_dir, f'evaluation_results_{ts}.json')
    report_path = os.path.join(results_dir, f'evaluation_report_{ts}.txt')

    # Convert sets to lists for JSON serialization
    def convert_sets(obj):
        if isinstance(obj, set):
            return list(obj)
        elif isinstance(obj, dict):
            return {k: convert_sets(v) for k, v in obj.items()}
        elif isinstance(obj, list):
            return [convert_sets(item) for item in obj]
        else:
            return obj

    json_results = convert_sets(results)

    # Save detailed results as JSON
    with open(json_path, 'w', encoding='utf-8') as f:
        json.dump(json_results, f, indent=2)

    # Save report as text
    with open(report_path, 'w', encoding='utf-8') as f:
        f.write(report)

    print(f"Saved evaluation JSON: {json_path}")
    print(f"Saved evaluation report: {report_path}")


def run_scalability_tests():
    """
    Run only scalability tests (100, 1000, 5000, 10000 nodes).
    """
    print("Smart Path Finder - Scalability Tests")
    print("=" * 40)

    runner = EvaluationRunner()

    try:
        start_time = time.time()
        results = runner.run_scalability_tests()
        end_time = time.time()

        total_time = end_time - start_time
        print(f"Total runtime: {total_time:.2f} seconds")
        print()

        # Generate report from run_scalability_tests results
        report_data = {
            'total_scenarios': len(results.get('scenarios', [])),
            'scenarios': results.get('scenarios', []),
            'summary': {
                'test_type': 'scalability_tests',
                'graph_sizes': results.get('graph_sizes', [100, 1000, 5000, 10000])
            }
        }
        report = runner.generate_evaluation_report(report_data)
        print(report)

        # Save results
        save_evaluation_results({'scalability_tests': results}, report)

    except Exception as e:
        print(f"Error during scalability tests: {e}")
        import traceback
        traceback.print_exc()


def run_complexity_analysis():
    """
    Run complexity analysis on different graph sizes.
    """
    print("Smart Path Finder - Complexity Analysis")
    print("=" * 40)

    runner = EvaluationRunner()

    try:
        start_time = time.time()
        results = runner.run_complexity_analysis()
        end_time = time.time()

        total_time = end_time - start_time
        print(f"Total runtime: {total_time:.2f} seconds")
        print()

        # Generate report from run_complexity_analysis results
        report_data = {
            'total_scenarios': len(results.get('scenarios', [])),
            'scenarios': results.get('scenarios', []),
            'summary': {
                'test_type': 'complexity_analysis',
                'complexity_trends': results.get('complexity_trends', {})
            }
        }
        report = runner.generate_evaluation_report(report_data)
        print(report)

        # Save results
        save_evaluation_results({'complexity_analysis': results}, report)

    except Exception as e:
        print(f"Error during complexity analysis: {e}")
        import traceback
        traceback.print_exc()


def main():
    """
    Main entry point with command line options.
    """
    if len(sys.argv) > 1:
        command = sys.argv[1].lower()

        if command == 'scalability':
            run_scalability_tests()
        elif command == 'complexity':
            run_complexity_analysis()
        elif command == 'full':
            run_comprehensive_benchmarks()
        else:
            print("Usage: python evaluation/evaluation_runner.py [scalability|complexity|full]")
            print("  scalability: Run scalability tests (100-10000 nodes)")
            print("  complexity: Run complexity analysis")
            print("  full: Run comprehensive evaluation (default)")
    else:
        # Default to comprehensive benchmarks
        run_comprehensive_benchmarks()


if __name__ == "__main__":
    main()
