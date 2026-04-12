#!/usr/bin/env python3
"""
Simple test functions for quick evaluation testing
"""

import sys
import os

# Add paths
sys.path.insert(0, os.path.dirname(__file__))
sys.path.insert(0, os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'evaluation')))

from test_cases import TestCases
from evaluation_runner import EvaluationRunner

def test_scenario(scenario_name):
    """
    Test a specific scenario by name.

    Usage: test_scenario('small_basic')
    """
    runner = EvaluationRunner()
    results = runner.run_scenario_test(scenario_name)

    print(f"Results for {scenario_name}:")
    print(f"  Status: {results.get('status', 'unknown')}")
    if 'average_time' in results:
        print(f"  Average Time: {results['average_time']:.2f} ms")
    if 'memory_usage' in results:
        print(f"  Memory Usage: {results['memory_usage']:.2f} MB")
    if 'num_queries' in results:
        print(f"  Queries Run: {results['num_queries']}")

    return results

def test_all_scenarios():
    """
    Test all available scenarios.

    Usage: test_all_scenarios()
    """
    runner = EvaluationRunner()
    results = runner.run_all_scenarios()

    print(f"Ran {results['total_scenarios']} scenarios")
    print("\nScenario Status Summary:")
    for scenario in results['scenarios']:
        name = scenario.get('scenario_name', 'unknown')
        status = scenario.get('status', 'unknown')
        avg_time = scenario.get('average_time', 'N/A')
        print(f"  {name}: {status} ({avg_time} ms avg)" if isinstance(avg_time, (int, float)) else f"  {name}: {status}")

    return results

def test_performance_comparison(scenarios=None):
    """
    Test performance comparison across scenarios.

    Usage: test_performance_comparison(['small_basic', 'medium_standard'])
    """
    if scenarios is None:
        scenarios = ['small_basic', 'medium_standard', 'large_5000_standard']

    runner = EvaluationRunner()
    results = runner.run_performance_comparison(scenarios)

    print("Performance Comparison Results:")
    print("-" * 40)
    for result in results['results']:
        name = result.get('scenario_name', 'unknown')
        avg_time = result.get('average_time', 'N/A')
        memory = result.get('memory_usage', 'N/A')
        print(f"{name}:")
        print(f"  Avg Time: {avg_time} ms" if isinstance(avg_time, (int, float)) else f"  Avg Time: {avg_time}")
        print(f"  Memory: {memory} MB" if isinstance(memory, (int, float)) else f"  Memory: {memory}")

    if results.get('recommendations'):
        print("\nRecommendations:")
        for rec in results['recommendations']:
            print(f"  • {rec}")

    return results

def generate_full_report(save_to_file=True):
    """
    Generate a comprehensive evaluation report.

    Usage: generate_full_report()  # Saves to evaluation_report.txt
    """
    runner = EvaluationRunner()
    results = runner.run_all_scenarios()
    report = runner.generate_evaluation_report(results)

    print("Full Evaluation Report:")
    print("=" * 50)
    print(report)

    if save_to_file:
        with open('evaluation_report.txt', 'w') as f:
            f.write(report)
        print("\nReport saved to evaluation_report.txt")

    return report

def show_available_scenarios():
    """
    Show all available test scenarios.

    Usage: show_available_scenarios()
    """
    TestCases.print_scenario_summary()

def quick_test():
    """
    Run a quick test of the most important scenarios.

    Usage: quick_test()
    """
    print("Running Quick Evaluation Test")
    print("=" * 40)

    # Test a few key scenarios
    scenarios_to_test = ['small_basic', 'medium_standard', 'large_5000_standard']

    for scenario in scenarios_to_test:
        print(f"\nTesting {scenario}...")
        result = test_scenario(scenario)

    # Generate summary
    print("\n" + "=" * 40)
    print("Quick Test Summary:")
    runner = EvaluationRunner()
    comparison = runner.run_performance_comparison(scenarios_to_test)

    for result in comparison['results']:
        name = result.get('scenario_name', 'unknown')
        avg_time = result.get('average_time', 0)
        print(f"  {name}: {avg_time:.2f} ms average")

# Example usage when run directly
if __name__ == "__main__":
    print("Evaluation Test Functions Available:")
    print("- test_scenario(name)")
    print("- test_all_scenarios()")
    print("- test_performance_comparison([names])")
    print("- generate_full_report()")
    print("- show_available_scenarios()")
    print("- quick_test()")
    print("\nExample: quick_test()")
    quick_test()