"""
Evaluation runner - orchestrates comprehensive testing
"""

import random
import time
from typing import List, Dict, Any, Optional
import sys
import os

# Add performance_tester to path
sys.path.insert(0, os.path.dirname(__file__))
from performance_tester import PerformanceTester
import sys
import os

# Add query path for imports
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'query'))
from test_cases import TestCases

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
        self.test_cases = TestCases()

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
        print(f"Graph: {scenario['num_nodes']} nodes, {scenario['edges_per_node']} edges/node")
        print(f"Queries: {scenario['num_queries']} tests")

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
        all_scenarios = []
        all_scenarios.extend(self.test_cases.get_small_graph_tests())
        all_scenarios.extend(self.test_cases.get_medium_graph_tests())
        all_scenarios.extend(self.test_cases.get_large_graph_tests())
        all_scenarios.extend(self.test_cases.get_constraint_tests())
        all_scenarios.extend(self.test_cases.get_hourly_variation_tests())

        for scenario in all_scenarios:
            if scenario['name'] == scenario_name:
                return scenario
        return None

    def _run_actual_scenario(self, scenario: Dict[str, Any], graph_generator, pathfinder_class) -> Dict[str, Any]:
        """Run actual performance tests with implemented components."""
        # Generate graph
        graph = graph_generator.generate_graph(scenario['num_nodes'], scenario['edges_per_node'])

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
        num_nodes = scenario['num_nodes']
        query_types = scenario.get('query_types', ['simple'])

        for i in range(scenario['num_queries']):
            # Generate random source and destination
            source = random.randint(0, num_nodes - 1)
            destination = random.randint(0, num_nodes - 1)

            # Ensure source != destination
            while destination == source:
                destination = random.randint(0, num_nodes - 1)

            # Create query based on type
            query_type = random.choice(query_types)

            if query_type == 'simple':
                # Basic query
                query = self._create_simple_query(source, destination)
            elif query_type == 'constrained':
                # Query with constraints
                query = self._create_constrained_query(source, destination, num_nodes)
            elif query_type == 'hourly':
                # Query with specific hour
                query = self._create_hourly_query(source, destination)
            elif query_type == 'avoid_nodes':
                # Query avoiding specific nodes
                query = self._create_avoid_nodes_query(source, destination, num_nodes)
            elif query_type == 'avoid_edges':
                # Query avoiding specific edges
                query = self._create_avoid_edges_query(source, destination, num_nodes)
            else:
                query = self._create_simple_query(source, destination)

            queries.append(query)

        return queries

    def _create_simple_query(self, source: int, destination: int):
        """Create a simple query (when Query class is implemented)."""
        # For now, return a dict - will be converted to Query object when implemented
        return {
            'source': source,
            'destination': destination,
            'hour': 9,  # Default morning hour
            'avoid_nodes': None,
            'avoid_edges': None
        }

    def _create_constrained_query(self, source: int, destination: int, num_nodes: int):
        """Create a query with constraints."""
        avoid_nodes = set(random.sample(range(num_nodes), min(3, num_nodes // 10)))
        return {
            'source': source,
            'destination': destination,
            'hour': random.randint(0, 23),
            'avoid_nodes': avoid_nodes,
            'avoid_edges': None
        }

    def _create_hourly_query(self, source: int, destination: int):
        """Create a query for a specific hour."""
        return {
            'source': source,
            'destination': destination,
            'hour': random.randint(0, 23),
            'avoid_nodes': None,
            'avoid_edges': None
        }

    def _create_avoid_nodes_query(self, source: int, destination: int, num_nodes: int):
        """Create a query that avoids specific nodes."""
        avoid_count = random.randint(1, min(5, num_nodes // 20))
        avoid_nodes = set(random.sample(range(num_nodes), avoid_count))
        return {
            'source': source,
            'destination': destination,
            'hour': 9,
            'avoid_nodes': avoid_nodes,
            'avoid_edges': None
        }

    def _create_avoid_edges_query(self, source: int, destination: int, num_nodes: int):
        """Create a query that avoids specific edges."""
        # For simplicity, just avoid some random edges
        avoid_edges = set()
        for _ in range(random.randint(1, 3)):
            from_node = random.randint(0, num_nodes - 1)
            to_node = random.randint(0, num_nodes - 1)
            if from_node != to_node:
                avoid_edges.add((from_node, to_node))
        return {
            'source': source,
            'destination': destination,
            'hour': 9,
            'avoid_nodes': None,
            'avoid_edges': avoid_edges
        }

    def _generate_mock_results(self, scenario: Dict[str, Any]) -> Dict[str, Any]:
        """Generate mock results for demonstration when components aren't implemented."""
        num_queries = scenario['num_queries']
        base_time = scenario['num_nodes'] * 0.01  # Rough scaling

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
        memory_mb = scenario['num_nodes'] * scenario['edges_per_node'] * 0.0001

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
        pass
