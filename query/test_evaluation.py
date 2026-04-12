#!/usr/bin/env python3
"""
Quick test script for the evaluation system
"""

import sys
import os

# Add paths
sys.path.insert(0, os.path.dirname(__file__))
sys.path.insert(0, os.path.normpath(os.path.join(os.path.dirname(__file__), '..')))
sys.path.insert(0, os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'evaluation')))

from test_cases import TestCases
from evaluation_runner import EvaluationRunner

def main():
    print("Testing Evaluation System")
    print("=" * 40)

    # Show available scenarios
    print("\nAvailable Test Scenarios:")
    TestCases.print_scenario_summary()

    # Initialize evaluation runner
    runner = EvaluationRunner()

    # Test a small scenario
    print("\n" + "=" * 40)
    print("Testing small_basic scenario...")
    results = runner.run_scenario_test('small_basic')

    print(f"Status: {results.get('status', 'unknown')}")
    if 'average_time' in results:
        print(f"Average Query Time: {results['average_time']:.2f} ms")
    if 'memory_usage' in results:
        print(f"Estimated Memory: {results['memory_usage']:.2f} MB")

    # Test performance comparison
    print("\n" + "=" * 40)
    print("Running performance comparison...")
    comparison = runner.run_performance_comparison(['small_basic', 'medium_standard'])

    print("Comparison Results:")
    for result in comparison['results']:
        name = result.get('scenario_name', 'unknown')
        status = result.get('status', 'unknown')
        avg_time = result.get('average_time', 'N/A')
        print(f"  {name}: {status} - {avg_time} ms avg" if isinstance(avg_time, (int, float)) else f"  {name}: {status}")

    # Generate report
    print("\n" + "=" * 40)
    print("Generating Evaluation Report...")
    report = runner.generate_evaluation_report({'scenarios': [results]})
    print(report)

if __name__ == "__main__":
    main()