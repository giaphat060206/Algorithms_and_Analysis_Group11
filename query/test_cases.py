"""
Test cases for evaluation
"""

from typing import List, Dict, Any, Optional

class TestCases:
    """
    Defines test scenarios for evaluation.
    
    Benchmark scenarios:
    - Small graph scenarios (100 nodes): Quick tests for algorithm correctness
    - Medium graph scenarios (1000 nodes): Performance evaluation on moderate scale
    - Large graph scenarios (5000, 10000 nodes): Stress testing and scalability analysis
    
    Each scenario includes:
    - Graph parameters (size, density)
    - Query configurations (number, types, constraints)
    """
    
    @staticmethod
    def get_small_graph_tests():
        """
        Get test cases for small graphs (100 nodes).
        
        Purpose: Validate algorithm correctness and basic functionality.
        - 100 nodes with varying edge densities
        - Mix of simple and constrained queries
        - Different time periods (rush hour vs off-peak)
        """
        scenarios = [
            {
                'name': 'small_basic',
                'num_nodes': 100,
                'edges_per_node': 3,
                'num_queries': 10,
                'query_types': ['simple', 'constrained']
            },
            {
                'name': 'small_dense',
                'num_nodes': 100,
                'edges_per_node': 8,
                'num_queries': 15,
                'query_types': ['simple', 'avoid_nodes', 'avoid_edges']
            },
            {
                'name': 'small_hourly',
                'num_nodes': 100,
                'edges_per_node': 5,
                'num_queries': 20,
                'query_types': ['hourly_variation']
            }
        ]
        return scenarios
    
    @staticmethod
    def get_medium_graph_tests():
        """
        Get test cases for medium graphs (1000 nodes).
        
        Purpose: Evaluate performance on realistic urban-scale networks.
        - 1000 nodes representing city neighborhoods
        - Balanced edge density for realistic connectivity
        - Comprehensive query testing including constraints
        """
        scenarios = [
            {
                'name': 'medium_standard',
                'num_nodes': 1000,
                'edges_per_node': 5,
                'num_queries': 50,
                'query_types': ['simple', 'constrained', 'hourly']
            },
            {
                'name': 'medium_high_density',
                'num_nodes': 1000,
                'edges_per_node': 10,
                'num_queries': 75,
                'query_types': ['simple', 'avoid_nodes', 'avoid_edges', 'hourly_variation']
            },
            {
                'name': 'medium_sparse',
                'num_nodes': 1000,
                'edges_per_node': 3,
                'num_queries': 30,
                'query_types': ['simple', 'constrained']
            }
        ]
        return scenarios
    
    @staticmethod
    def get_large_graph_tests():
        """
        Get test cases for large graphs (5000, 10000 nodes).
        
        Purpose: Stress testing for scalability and performance limits.
        - Large-scale networks (metropolitan areas)
        - Varying densities to test algorithm robustness
        - Extensive query sets for statistical analysis
        """
        scenarios = [
            {
                'name': 'large_5000_standard',
                'num_nodes': 5000,
                'edges_per_node': 5,
                'num_queries': 100,
                'query_types': ['simple', 'constrained', 'hourly']
            },
            {
                'name': 'large_5000_dense',
                'num_nodes': 5000,
                'edges_per_node': 8,
                'num_queries': 150,
                'query_types': ['simple', 'avoid_nodes', 'avoid_edges', 'hourly_variation']
            },
            {
                'name': 'large_10000_standard',
                'num_nodes': 10000,
                'edges_per_node': 5,
                'num_queries': 200,
                'query_types': ['simple', 'constrained', 'hourly']
            },
            {
                'name': 'large_10000_sparse',
                'num_nodes': 10000,
                'edges_per_node': 3,
                'num_queries': 100,
                'query_types': ['simple', 'avoid_nodes']
            }
        ]
        return scenarios
    
    @staticmethod
    def get_constraint_tests():
        """
        Get test cases with avoided nodes/edges.
        
        Purpose: Test algorithm robustness with routing constraints.
        - Various constraint scenarios (single/multiple avoids)
        - Different graph sizes to evaluate constraint handling
        """
        scenarios = [
            {
                'name': 'constraints_small',
                'num_nodes': 100,
                'edges_per_node': 5,
                'num_queries': 20,
                'query_types': ['avoid_single_node', 'avoid_multiple_nodes', 'avoid_edges']
            },
            {
                'name': 'constraints_medium',
                'num_nodes': 1000,
                'edges_per_node': 5,
                'num_queries': 50,
                'query_types': ['avoid_single_node', 'avoid_multiple_nodes', 'avoid_edges']
            }
        ]
        return scenarios
    
    @staticmethod
    def get_hourly_variation_tests():
        """
        Get test cases exploring hourly travel time variations.
        
        Purpose: Evaluate temporal routing performance.
        - Same routes at different hours (rush hour vs midnight)
        - Measure impact of time-dependent travel times
        """
        scenarios = [
            {
                'name': 'hourly_small',
                'num_nodes': 100,
                'edges_per_node': 5,
                'num_queries': 24,  # One query per hour
                'query_types': ['hourly_sweep']
            },
            {
                'name': 'hourly_medium',
                'num_nodes': 1000,
                'edges_per_node': 5,
                'num_queries': 48,  # Multiple routes per hour
                'query_types': ['hourly_sweep', 'rush_hour_comparison']
            }
        ]
        return scenarios
    
    @staticmethod
    def get_all_scenarios() -> List[Dict[str, Any]]:
        """
        Get all available test scenarios.
        
        Returns:
            List of all scenarios from all categories
        """
        all_scenarios = []
        all_scenarios.extend(TestCases.get_small_graph_tests())
        all_scenarios.extend(TestCases.get_medium_graph_tests())
        all_scenarios.extend(TestCases.get_large_graph_tests())
        all_scenarios.extend(TestCases.get_constraint_tests())
        all_scenarios.extend(TestCases.get_hourly_variation_tests())
        return all_scenarios
    
    @staticmethod
    def get_scenario_by_name(name: str) -> Optional[Dict[str, Any]]:
        """
        Find a scenario by name.
        
        Args:
            name: Scenario name to find
            
        Returns:
            Scenario dict if found, None otherwise
        """
        all_scenarios = TestCases.get_all_scenarios()
        for scenario in all_scenarios:
            if scenario['name'] == name:
                return scenario
        return None
    
    @staticmethod
    def get_scenarios_by_size(size_category: str) -> List[Dict[str, Any]]:
        """
        Get scenarios filtered by size category.
        
        Args:
            size_category: 'small', 'medium', 'large', 'constraint', or 'hourly'
            
        Returns:
            List of scenarios matching the category
        """
        if size_category == 'small':
            return TestCases.get_small_graph_tests()
        elif size_category == 'medium':
            return TestCases.get_medium_graph_tests()
        elif size_category == 'large':
            return TestCases.get_large_graph_tests()
        elif size_category == 'constraint':
            return TestCases.get_constraint_tests()
        elif size_category == 'hourly':
            return TestCases.get_hourly_variation_tests()
        else:
            return []
    
    @staticmethod
    def print_scenario_summary():
        """
        Print a summary of all available test scenarios.
        """
        print("Available Test Scenarios:")
        print("=" * 50)
        
        categories = [
            ('Small Graphs (100 nodes)', TestCases.get_small_graph_tests()),
            ('Medium Graphs (1000 nodes)', TestCases.get_medium_graph_tests()),
            ('Large Graphs (5000-10000 nodes)', TestCases.get_large_graph_tests()),
            ('Constraint Tests', TestCases.get_constraint_tests()),
            ('Hourly Variation Tests', TestCases.get_hourly_variation_tests())
        ]
        
        total_scenarios = 0
        total_queries = 0
        
        for category_name, scenarios in categories:
            print(f"\n{category_name}:")
            print("-" * 30)
            for scenario in scenarios:
                print(f"  {scenario['name']}: {scenario['num_nodes']} nodes, "
                      f"{scenario['edges_per_node']} edges/node, "
                      f"{scenario['num_queries']} queries")
                total_scenarios += 1
                total_queries += scenario['num_queries']
        
        print(f"\nTotal: {total_scenarios} scenarios, {total_queries} queries")
    
    @staticmethod
    def create_test_script(scenario_name: str = None) -> str:
        """
        Generate a test script for running scenarios.
        
        Args:
            scenario_name: Specific scenario to test (optional, generates general script if None)
            
        Returns:
            Python script as string
        """
        if scenario_name:
            script = f'''#!/usr/bin/env python3
"""
Test script for scenario: {scenario_name}
"""

import sys
import os

# Add paths
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'query'))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'evaluation'))

from test_cases import TestCases
from evaluation_runner import EvaluationRunner

def main():
    # Initialize
    runner = EvaluationRunner()
    
    # Run specific scenario
    print(f"Testing scenario: {scenario_name}")
    results = runner.run_scenario_test("{scenario_name}")
    
    # Print results
    print("\\nResults:")
    for key, value in results.items():
        if key != 'scenario_config':
            print(f"  {{key}}: {{value}}")
    
    # Generate report
    if 'status' in results and results['status'] == 'completed':
        report = runner.generate_evaluation_report({{'scenarios': [results]}})
        print("\\n" + report)

if __name__ == "__main__":
    main()
'''
        else:
            script = '''#!/usr/bin/env python3
"""
Comprehensive test script for all scenarios
"""

import sys
import os

# Add paths
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'query'))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'evaluation'))

from test_cases import TestCases
from evaluation_runner import EvaluationRunner

def main():
    # Initialize
    runner = EvaluationRunner()
    
    print("Running all test scenarios...")
    print("=" * 50)
    
    # Run all scenarios
    results = runner.run_all_scenarios()
    
    # Print summary
    print(f"\\nCompleted {{results['total_scenarios']}} scenarios")
    
    # Generate full report
    report = runner.generate_evaluation_report(results)
    print("\\n" + report)
    
    # Save report to file
    with open('evaluation_report.txt', 'w') as f:
        f.write(report)
    print("\\nReport saved to evaluation_report.txt")

if __name__ == "__main__":
    main()
'''
        
        return script
