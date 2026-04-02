"""
Constants and configuration values
"""

# Graph configuration
DEFAULT_NUM_NODES = 5000          # Number of nodes in generated graph
DEFAULT_EDGES_PER_NODE = 7        # Average edges per node
MAX_DISTANCE = 1000               # Maximum edge distance
MIN_DISTANCE = 1                  # Minimum edge distance

# Time configuration
HOURS_PER_DAY = 24                # Hours to track travel times for
MIN_TRAVEL_TIME = 1               # Minimum travel time
MAX_TRAVEL_TIME = 100             # Maximum travel time

# Performance testing
SMALL_GRAPH_SIZE = 100            # Small test graph
MEDIUM_GRAPH_SIZE = 1000          # Medium test graph
LARGE_GRAPH_SIZE = 5000           # Large test graph

# Output formatting
PATH_SEPARATOR = " -> "           # How to display path nodes
PRECISION_DECIMAL = 2             # Decimal places for output

# TODO: Add more constants as needed
# - File paths
# - Algorithm parameters
# - Performance thresholds
# - Error messages

HOURS_RANGE = range(HOURS_PER_DAY)  # Valid hours
