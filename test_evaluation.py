#!/usr/bin/env python3
"""
Compatibility wrapper for query/test_evaluation.py
"""

import importlib.util
import os
import sys

module_path = os.path.join(os.path.dirname(__file__), 'query', 'test_evaluation.py')
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'query'))

spec = importlib.util.spec_from_file_location('test_evaluation_module', module_path)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)

globals().update({k: v for k, v in module.__dict__.items() if not k.startswith('_')})
__all__ = ['main']