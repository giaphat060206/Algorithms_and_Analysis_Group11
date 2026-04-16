#!/usr/bin/env python3
"""
Comprehensive Evaluation Runner
Runs all evaluation benchmarks for the Smart Path Finder system.
"""

import sys
import os
import time
from typing import Dict, Any

# Add paths
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'evaluation'))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'query'))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'data'))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'algorithms'))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'core'))

from evaluation_runner import EvaluationRunner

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
        print(".2f")
        print()

        # Generate and display report
        report = runner.generate_evaluation_report(results)
        print(report)

        # Save detailed results
        save_evaluation_results(results, report)

        print("\nEvaluation completed successfully!")
        print("Results saved to evaluation_results.json and evaluation_report.txt")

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

    # Save detailed results as JSON
    with open('evaluation_results.json', 'w') as f:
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
        json.dump(json_results, f, indent=2)

    # Save report as text
    with open('evaluation_report.txt', 'w') as f:
        f.write(report)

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
        print(".2f")
        print()

        # Generate report
        report = runner.generate_evaluation_report({'sections': {'scalability_tests': results}})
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
        print(".2f")
        print()

        # Generate report
        report = runner.generate_evaluation_report({'sections': {'complexity_analysis': results}})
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
            print("Usage: python run_evaluation.py [scalability|complexity|full]")
            print("  scalability: Run scalability tests (100-10000 nodes)")
            print("  complexity: Run complexity analysis")
            print("  full: Run comprehensive evaluation (default)")
    else:
        # Default to comprehensive benchmarks
        run_comprehensive_benchmarks()

if __name__ == "__main__":
    main()