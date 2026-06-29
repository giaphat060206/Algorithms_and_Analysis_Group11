#!/usr/bin/env python3
"""
Quick test script for the evaluation system (moved from query/ to tests/)
"""

import sys
import os

# Add paths
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
sys.path.insert(0, os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'evaluation')))

from query.test_cases import TestCases
from evaluation.evaluation_runner import EvaluationRunner

def test_scenario(scenario_name='small_basic'):
    print(f"Testing scenario: {scenario_name}")
    runner = EvaluationRunner()
    results = runner.run_scenario_test(scenario_name)
    print(f"Status: {results.get('status', 'unknown')}")
    if 'average_time' in results:
        print(f"Average Query Time: {results['average_time']:.2f} ms")
    if 'memory_usage' in results:
        print(f"Estimated Memory: {results['memory_usage']:.2f} MB")
    # Pytest tests should assert behavior and return None implicitly.
    assert isinstance(results, dict)
    assert 'status' in results

def test_all_scenarios():
    print("Testing all scenarios")
    TestCases.print_scenario_summary()

def test_performance_comparison(scenarios=['small_basic', 'medium_standard']):
    print("Running performance comparison...")
    runner = EvaluationRunner()
    comparison = runner.run_performance_comparison(scenarios)
    print("Comparison Results:")
    for result in comparison['results']:
        name = result.get('scenario_name', 'unknown')
        status = result.get('status', 'unknown')
        avg_time = result.get('average_time', 'N/A')
        print(f"  {name}: {status} - {avg_time} ms avg" if isinstance(avg_time, (int, float)) else f"  {name}: {status}")

def generate_full_report():
    print("Generating full report")
    runner = EvaluationRunner()
    results = runner.run_scenario_test('small_basic')
    report = runner.generate_evaluation_report({'scenarios': [results]})
    print(report)

def show_available_scenarios():
    print("Available scenarios:")
    TestCases.print_scenario_summary()

def quick_test():
    print("Quick Test")
    print("=" * 40)
    show_available_scenarios()
    print("\n" + "=" * 40)
    test_scenario()
    print("\n" + "=" * 40)
    test_performance_comparison()
    print("\n" + "=" * 40)
    generate_full_report()

if __name__ == "__main__":
    quick_test()
