"""
Constants and configuration values
"""

# Graph configuration
DEFAULT_NUM_NODES = 5000          # Number of nodes in generated graph
DEFAULT_EDGES_PER_NODE = 7        # Average edges per node
MAX_DISTANCE = 1000               # Maximum edge distance
MIN_DISTANCE = 1                  # Minimum edge distance

# Grid-based graph generation parameters
GRID_EDGE_REMOVAL_PROB = 0.4      # Probability to remove orthogonal edge (40% default)
GRID_HIGHWAY_PROB = 0.15          # Probability to mark edge as highway (15% default)
HIGHWAY_DISTANCE_FACTOR = 0.7     # Highway distances are 30% shorter (0.7x base distance)
HIGHWAY_TIME_FACTOR = 0.8         # Highway travel times are 20% shorter (0.8x base time)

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
DATA_DIR = "data/"
OUTPUT_DIR = "output/"
QUERY_FILE = DATA_DIR + "queries.txt"
RESULT_FILE = OUTPUT_DIR + "results.txt"

# Input parsing
QUERY_SEPARATOR = "|"
LIST_SEPARATOR = ","
EDGE_FORMAT_LEFT = "("
EDGE_FORMAT_RIGHT = ")"

# Output labels
LABEL_PATH = "Path"
LABEL_DISTANCE = "Total Distance"
LABEL_TIME = "Total Time"
NO_PATH_MESSAGE = "No path found."

# - Algorithm parameters
# - Performance thresholds
# - Error messages
ERROR_INVALID_INPUT = "Invalid input format."
ERROR_FILE_WRITE = "Failed to write to file."
ERROR_FILE_READ = "Failed to read input file."

HOURS_RANGE = range(HOURS_PER_DAY)  # Valid hours
