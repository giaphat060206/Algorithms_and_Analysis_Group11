#!/usr/bin/env python3
"""
Compatibility wrapper for query/quick_test.py
"""

import importlib.util
import os
import sys

module_path = os.path.join(os.path.dirname(__file__), 'query', 'quick_test.py')
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'query'))

spec = importlib.util.spec_from_file_location('quick_test_module', module_path)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)

globals().update({k: v for k, v in module.__dict__.items() if not k.startswith('_')})
__all__ = ['test_scenario', 'test_all_scenarios', 'test_performance_comparison', 'generate_full_report', 'show_available_scenarios', 'quick_test']