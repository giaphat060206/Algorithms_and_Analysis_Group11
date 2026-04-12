"""
Query module - Handles user queries
Exports: Query, QueryProcessor
"""

import sys
import os
sys.path.insert(0, os.path.dirname(__file__))
sys.path.insert(0, os.path.normpath(os.path.join(os.path.dirname(__file__), '..')))

from .query import Query
from .query_processor import QueryProcessor

__all__ = ['Query', 'QueryProcessor']
