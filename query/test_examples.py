#!/usr/bin/env python3
"""
Examples of using test cases directly for custom testing
"""

import sys
import os
import random

# Add paths
sys.path.insert(0, os.path.dirname(__file__))
sys.path.insert(0, os.path.normpath(os.path.join(os.path.dirname(__file__), '..')))
sys.path.insert(0, os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'evaluation')))

from test_cases import TestCases

def example_custom_test():
    """
    Example of using test cases for custom testing logic
    """
    print("Custom Test Example")
    print("=" * 30)

    # Get a specific scenario
    scenario = TestCases.get_scenario_by_name('small_basic')
    if scenario:
        print(f"Testing scenario: {scenario['name']}")
        print(f"Graph size: {scenario['num_nodes']} nodes")
        print(f"Connectivity: {scenario['edges_per_node']} edges per node")
        print(f"Test queries: {scenario['num_queries']}")

        # Simulate running queries
        print("\nSimulating query execution...")
        total_time = 0
        for i in range(min(5, scenario['num_queries'])):  # Show first 5
            # Generate mock query
            source = random.randint(0, scenario['num_nodes'] - 1)
            dest = random.randint(0, scenario['num_nodes'] - 1)
            while dest == source:
                dest = random.randint(0, scenario['num_nodes'] - 1)

            # Mock execution time (scales with graph size)
            exec_time = random.uniform(0.5, 2.0) * (scenario['num_nodes'] / 100)
            total_time += exec_time

            print(f"  Query {i+1}: {source} → {dest} = {exec_time:.2f} ms")

        avg_time = total_time / min(5, scenario['num_queries'])
        print(f"\nAverage query time: {avg_time:.2f} ms")

def example_scenario_filtering():
    """
    Example of filtering scenarios by different criteria
    """
    print("\nScenario Filtering Examples")
    print("=" * 35)

    # Get all small scenarios
    small_scenarios = TestCases.get_scenarios_by_size('small')
    print(f"Small scenarios: {len(small_scenarios)}")
    for s in small_scenarios:
        print(f"  - {s['name']}: {s['num_nodes']} nodes")

    # Get all scenarios with constraints
    constraint_scenarios = TestCases.get_scenarios_by_size('constraint')
    print(f"\nConstraint scenarios: {len(constraint_scenarios)}")
    for s in constraint_scenarios:
        print(f"  - {s['name']}: {s['num_queries']} constrained queries")

    # Find scenarios with high query counts
    all_scenarios = TestCases.get_all_scenarios()
    high_query_scenarios = [s for s in all_scenarios if s['num_queries'] > 100]
    print(f"\nHigh-load scenarios (>100 queries): {len(high_query_scenarios)}")
    for s in high_query_scenarios:
        print(f"  - {s['name']}: {s['num_queries']} queries")

def example_generate_test_data():
    """
    Example of generating test data based on scenarios
    """
    print("\nTest Data Generation Example")
    print("=" * 32)

    scenario = TestCases.get_scenario_by_name('medium_standard')
    if scenario:
        print(f"Generating test data for: {scenario['name']}")

        # Generate sample queries
        sample_queries = []
        for i in range(min(10, scenario['num_queries'])):
            source = random.randint(0, scenario['num_nodes'] - 1)
            dest = random.randint(0, scenario['num_nodes'] - 1)
            while dest == source:
                dest = random.randint(0, scenario['num_nodes'] - 1)

            hour = random.randint(0, 23)
            query = {
                'id': i + 1,
                'source': source,
                'destination': dest,
                'hour': hour,
                'expected_complexity': 'high' if scenario['num_nodes'] > 1000 else 'medium'
            }
            sample_queries.append(query)

        print("Sample queries generated:")
        for q in sample_queries[:5]:  # Show first 5
            print(f"  Query {q['id']}: Node {q['source']} → {q['destination']} at {q['hour']:02d}:00")

def example_performance_prediction():
    """
    Example of predicting performance based on scenario characteristics
    """
    print("\nPerformance Prediction Example")
    print("=" * 33)

    scenarios = TestCases.get_all_scenarios()

    print("Predicted performance by scenario:")
    print("Scenario                  | Size | Queries | Est. Time | Est. Memory")
    print("-" * 70)

    for scenario in scenarios:
        size = scenario['num_nodes']
        queries = scenario['num_queries']
        edges = scenario['edges_per_node']

        # Rough performance prediction
        est_time_per_query = (size * edges) / 10000  # Mock formula
        est_total_time = est_time_per_query * queries
        est_memory = (size * edges * 8) / (1024 * 1024)  # Rough MB estimate

        print(f"{scenario['name']:<24} | {size:>4} | {queries:>7} | {est_total_time:>9.1f}s | {est_memory:>11.1f} MB")

if __name__ == "__main__":
    print("Test Cases Usage Examples")
    print("=" * 30)

    example_custom_test()
    example_scenario_filtering()
    example_generate_test_data()
    example_performance_prediction()

    print("\n" + "=" * 50)
    print("You can now use TestCases in your own testing scripts!")
    print("Available methods:")
    print("- TestCases.get_all_scenarios()")
    print("- TestCases.get_scenario_by_name(name)")
    print("- TestCases.get_scenarios_by_size(category)")
    print("- TestCases.print_scenario_summary()")