#!/usr/bin/env python3
"""
Compatibility wrapper for query/test_examples.py
"""

import importlib.util
import os
import sys

module_path = os.path.join(os.path.dirname(__file__), 'query', 'test_examples.py')
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'query'))

spec = importlib.util.spec_from_file_location('test_examples_module', module_path)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)

globals().update({k: v for k, v in module.__dict__.items() if not k.startswith('_')})
__all__ = ['example_custom_test', 'example_scenario_filtering', 'example_generate_test_data', 'example_performance_prediction']