# Smart Path Finder - Refined Architecture Documentation

## 📋 Overview

This document describes the **refactored architecture** based on pragmatic technical decisions that prioritize simplicity, performance, and maintainability.

Key Principles:
- ✅ No external libraries (built-in Python only)
- ✅ Adjacency list graph representation (memory efficient)
- ✅ Single Dijkstra implementation with parameterized weight functions
- ✅ Lightweight, focused classes with minimal abstraction overhead
- ✅ Event-driven query processing

---

## 🗂️ File Structure & Purpose

```
groupProject/
├── main.py                      # CLI entry point & user interface
├── README.txt                   # Setup instructions & video link
│
├── core/
│   ├── __init__.py             # Exports: Graph, Path
│   ├── graph.py                # Graph data structure (adjacency list)
│   └── path.py                 # Path result object
│
├── algorithms/
│   ├── __init__.py             # Exports: PathFinder
│   └── pathfinder.py           # Dijkstra's algorithm (single, reusable)
│
├── data/
│   ├── __init__.py             # Exports: GraphGenerator, DataLoader
│   ├── graph_generator.py      # Generate grid-based test graphs
│   ├── data_loader.py          # Save/load graph to/from files
│   └── sample_data.txt         # Example graph data format
│
├── query/
│   ├── __init__.py             # Exports: Query, QueryProcessor
│   ├── query.py                # Query class with validation
│   └── query_processor.py      # Process queries & return results
│
├── evaluation/
│   ├── __init__.py             # Exports: PerformanceTester, EvaluationRunner
│   ├── performance_tester.py   # Benchmark runtime & memory
│   ├── test_cases.py           # Define test scenarios
│   └── evaluation_runner.py    # Coordinate full evaluation
│
├── utils/
│   ├── __init__.py             # Exports: constants, helpers, io_handler
│   ├── constants.py            # Graph size, time ranges, output format
│   ├── helpers.py              # Utility functions (formatting, etc.)
│   └── io_handler.py           # File I/O & formatted output
│
├── tests/
│   ├── __init__.py
│   ├── test_graph.py           # Unit tests for Graph
│   ├── test_algorithms.py      # Unit tests for PathFinder
│   ├── test_queries.py         # Unit tests for Query processing
│   └── test_edge_cases.py      # Edge cases & integration tests
│
└── docs/
    ├── ARCHITECTURE_EVALUATION.md    # Comparison of decisions
    ├── FILE_ARCHITECTURE.md          # This file
    ├── DESIGN.md                     # Design documentation
    └── COMPLEXITY_ANALYSIS.md        # Time/space complexity
```

---

## 📄 Detailed File Descriptions

### **Core Module** (`core/`)

#### `graph.py` — Graph Data Structure
**Purpose:** Represents the road network as a directed graph.

**Key Design:**
- Uses **adjacency list** (dictionary of lists of tuples)
- Each edge stored as: `(neighbor_id, distance, [t0, t1, ..., t23])`
- Memory efficient for thousands of nodes

**Public Methods:**
- `add_node(node_id)` — Add a location
- `add_edge(from_node, to_node, distance, hourly_times)` — Add road with distance & hourly times
- `get_neighbors(node_id)` — Get adjacent roads from a node
- `get_all_nodes()` — List all nodes
- `get_node_count()` / `get_edge_count()` — Get statistics

**Usage Example:**
```python
from core import Graph

graph = Graph()
graph.add_node(1)
graph.add_node(2)
graph.add_edge(1, 2, distance=15.5, hourly_times=[10, 11, 12, ..., 13])
# Adjacency list: {1: [(2, 15.5, [10, 11, ...])], 2: []}
```

---

#### `path.py` — Path Result Object
**Purpose:** Stores and formats pathfinding results.

**Key Attributes:**
- `nodes` — Ordered list of node IDs in the path
- `total_distance` — Sum of edge distances
- `total_travel_time` — Sum of edge travel times
- `optimization_type` — "distance", "time_hour_X", or "unknown"

**Public Methods:**
- `get_node_sequence()` — Return node list
- `__str__()` — Format for display
- `__bool__()` — Truthiness check (is path valid?)

**Usage Example:**
```python
from core import Path

path = Path([1, 5, 9], total_distance=42.5, total_travel_time=65.0, optimization_type="distance")
print(path)
# Output: Route: 1 → 5 → 9
#         Distance: 42.50
#         Travel Time: 65.00
```

---

### **Algorithms Module** (`algorithms/`)

#### `pathfinder.py` — Dijkstra's Algorithm & Coordination
**Purpose:** Implements shortest path computation with flexible weight functions.

**Architecture:**
- Single `dijkstra()` method accepts parameterized `weight_fn`
- Specialized wrappers: `find_shortest_distance_path()`, `find_shortest_time_path()`
- Public method `find_paths()` runs both optimizations per query

**Key Methods:**
- `dijkstra(source, dest, weight_fn, avoid_nodes, avoid_edges)` 
  - Core Dijkstra implementation
  - `weight_fn`: Lambda to extract weight from edge tuple
  - Returns `Path` object or `None`

- `find_shortest_distance_path(source, dest, ...)`
  - Specializes Dijkstra for distance optimization
  - Weight function: `lambda edge: edge[1]` (distance is index 1)

- `find_shortest_time_path(source, dest, hour, ...)`
  - Specializes Dijkstra for travel time optimization
  - Weight function: `lambda edge: edge[2][hour]` (times are index 2)

- `find_paths(source, dest, hour, avoid_nodes, avoid_edges)`
  - **Main entry point** — runs both optimizations
  - Returns tuple: `(distance_path, time_path)`

**Algorithm Details:**
- **Time Complexity:** O(V² + E) where V = nodes, E = edges
  - (Could be optimized to O((V + E) log V) with proper priority queue)
- **Space Complexity:** O(V) for distances and previous node tracking
- **Constraint Handling:** O(1) set lookups inline during edge relaxation

**Usage Example:**
```python
from algorithms import PathFinder

pathfinder = PathFinder(graph)

# Find both paths at hour 14 (2:00 PM)
distance_path, time_path = pathfinder.find_paths(
    source=42, 
    destination=7500, 
    hour=14,
    avoid_nodes={500, 1203},
    avoid_edges={(500, 501), (1203, 1204)}
)

print(f"Shortest Distance: {distance_path}")
print(f"Fastest Route: {time_path}")
```

---

### **Data Module** (`data/`)

#### `graph_generator.py` — Graph Generation
**Purpose:** Create large-scale, realistic test graphs without external libraries.

**Strategy:** Grid-based graph with controlled randomization
1. Place nodes on a 100×100 grid (10,000 nodes)
2. Connect orthogonal neighbors (up, down, left, right)
3. Randomly remove ~10-15% of edges (realistic road gaps)
4. Add ~1-2% long-range edges (highways/bypasses)
5. Generate distances from Euclidean + random variation
6. Create hourly travel times with rush hour peaks

**Key Methods:**
- `generate_graph(num_nodes, edges_per_node)` — Main generation
- `_add_nodes()`, `_add_edges()` — Helper methods
- `_generate_edge_data()`, `_generate_travel_times()` — Data creation

**Expected Output:**
- Graph with ~10,000 nodes and ~30,000-40,000 edges
- Realistic travel time patterns (low at night, peaks 7-9 AM, 5-7 PM)
- Consistently connected network

---

#### `data_loader.py` — Data Persistence
**Purpose:** Save and load graphs for reproducible testing.

**Key Methods:**
- `save_graph(graph, filepath)` — Serialize to file
- `load_graph(filepath)` — Deserialize from file
- `export_for_evaluation()` — Summary statistics for reports

**File Format:** JSON (human-readable, debuggable)

---

### **Query Module** (`query/`)

#### `query.py` — Query Representation
**Purpose:** Encapsulate and validate user queries.

**Key Attributes:**
- `source` — Starting node ID
- `destination` — Destination node ID
- `hour` — Hour of day (0-23) for travel time
- `avoid_nodes` — Set of nodes to circumvent
- `avoid_edges` — Set of edges to avoid

**Key Methods:**
- `__init__(source, dest, hour=0, avoid_nodes=None, avoid_edges=None)`
  - Auto-clamps hour to 0-23 range
  - Initializes sets safely

- `is_valid(graph)` 
  - Checks if source/dest exist in graph
  - Validates avoided nodes/edges
  - Returns `(is_valid, error_message)`

**Usage Example:**
```python
from query import Query

query = Query(
    source=42,
    destination=7500,
    hour=14,
    avoid_nodes={500, 1203},
    avoid_edges={(500, 501)}
)

is_valid, error = query.is_valid(graph)
if not is_valid:
    print(f"Query invalid: {error}")
```

---

#### `query_processor.py` — Query Execution
**Purpose:** Coordinate query validation, pathfinding, and result collection.

**Key Methods:**
- `process_query(query)` 
 - `process_query(query, include_original=False)` — Validate and find paths. Set `include_original=True` to compute unconstrained baseline `original_distance_path`/`original_time_path` used for comparison (disabled by default for performance).
  - Validates query against graph
  - Calls PathFinder for both paths
  - Returns result dictionary with keys:
    - `'valid'` (bool)
    - `'error'` (str, empty if valid)
    - `'distance_path'` (Path or None)
    - `'time_path'` (Path or None)

- `process_batch_queries(queries)`
  - Process multiple queries at once
  - Useful for benchmarking and evaluation

**Workflow:**
```
User Query → Validate → PathFinder → Result Dictionary
```

---

### **Evaluation Module** (`evaluation/`)

#### `performance_tester.py` — Performance Metrics
**Purpose:** Measure and track algorithm performance under various scenarios.

**Key Methods:**
- `measure_pathfinding_time(pathfinder, query)` — Execution time in ms
- `measure_memory_usage(graph)` — Memory consumption estimate
- `run_scenario_benchmark(pathfinder, queries)` — Multi-query benchmark
- `generate_report(results)` — Compile results into readable format

**Scenarios to Test:**
- Small graphs (100 nodes)
- Medium graphs (1,000 nodes)
- Large graphs (5,000+ nodes)
- Queries with/without constraints
- Different hours (rush vs. off-peak)

---

#### `test_cases.py` — Test Scenario Definitions
**Purpose:** Define comprehensive test suites for evaluation.

**Test Categories:**
- `get_small_graph_tests()` — 10-100 nodes
- `get_medium_graph_tests()` — 100-1,000 nodes
- `get_large_graph_tests()` — 1,000+ nodes
- `get_constraint_tests()` — With avoided nodes/edges
- `get_hourly_variation_tests()` — Different times of day

---

#### `evaluation_runner.py` — Evaluation Orchestration
**Purpose:** Coordinate and automate the complete evaluation process.

**Key Methods:**
- `run_full_evaluation(graph)` — Execute all test scenarios
- `run_complexity_analysis(graph)` — Theoretical analysis
- `run_scalability_tests(graph_sizes)` — Performance across sizes
- `compile_results(results)` — Final report generation

---

### **Utils Module** (`utils/`)

#### `constants.py` — Configuration & Constants
**Purpose:** Centralize magic numbers for easy adjustment.

**Key Constants:**
```python
DEFAULT_NUM_NODES = 5000          # Graph size for testing
DEFAULT_EDGES_PER_NODE = 7        # Realistic road network density
HOURS_PER_DAY = 24                # Travel time granularity
MAX_DISTANCE = 1000               # Edge weight bounds
MIN_TRAVEL_TIME = 1
MAX_TRAVEL_TIME = 100
```

**Benefits:**
- Change graph size once; affects all generation code
- Easy tuning for different evaluation scenarios
- Self-documenting configuration

---

#### `helpers.py` — Utility Functions
**Purpose:** Provide reusable helper functions across modules.

**Common Functions:**
- `calculate_distance(x1, y1, x2, y2)` — Euclidean distance
- `generate_random_hours(base_value, num_values)` — Rush hour simulation
- `format_path_output(path)` — Pretty-print paths
- `validate_input(value, min, max)` — Range checking

---

#### `io_handler.py` — Input/Output Management
**Purpose:** Handle file I/O and formatted output consistently.

**Key Methods:**
- `read_queries_from_file(filepath)` — Parse queries.txt
- `write_result_to_console(path)` — Display to terminal
- `write_result_to_file(path, filepath)` — Save to file
- `format_result(path_distance, path_time, query)` — RFC result formatting

**Output Format:**
```
============================================================
Query: Node 42 → Node 7500 | Hour: 14
============================================================

[Path 1 – Minimum Distance]
Route      : 42 → 105 → 863 → 2041 → 7500
Distance   : 48.3 km
Travel Time: 73.5 min

[Path 2 – Minimum Travel Time]
Route      : 42 → 106 → 990 → 7500
Distance   : 61.7 km
Travel Time: 58.2 min
============================================================
```

---

### **Tests Module** (`tests/`)

#### Test Files Overview

1. **`test_graph.py`** — Graph data structure tests
   - Adding nodes/edges
   - Retrieving neighbors
   - Statistics (node/edge count)
   - Large graph handling

2. **`test_algorithms.py`** — Dijkstra implementation tests
   - Simple path finding
   - Constraint handling (avoided nodes/edges)
   - No path scenarios
   - Time vs. distance correctness

3. **`test_queries.py`** — Query processing tests
   - Valid query execution
   - Invalid input handling
   - Constraint application
   - Hour parameter clamping

4. **`test_edge_cases.py`** — Edge cases & integration tests
   - Single node graphs
   - Disconnected components
   - All nodes avoided
   - Large-scale graphs (thousands of nodes)
   - Dynamic graph updates

---

### **Main Entry Point** (`main.py`)

**Purpose:** CLI interface for user interaction.

**Responsibilities:**
1. Initialize graph (load or generate)
2. Accept user queries (interactive or batch file)
3. Call QueryProcessor
4. Display formatted results
5. Handle errors gracefully

**Usage Modes:**
- **Interactive:** Prompt user for source, destination, hour, avoidances
- **Batch:** Read queries from `queries.txt` file
- **Demo:** Pre-defined test cases for video demonstration

---

### **Documentation** (`docs/`)

#### `ARCHITECTURE_EVALUATION.md`
Comparative analysis of this architecture vs. alternatives.

#### `FILE_ARCHITECTURE.md`
This file — the detailed guide to all modules and their purposes.

#### `DESIGN.md`
High-level design decisions, trade-offs, and justifications.

#### `COMPLEXITY_ANALYSIS.md`
Theoretical time/space complexity analysis and empirical results.

---

## 🔄 Data Flow Diagram

```
┌─────────────────┐
│   User Input    │
│  (main.py)      │
└────────┬────────┘
         │
         ▼
┌─────────────────────────┐
│  Query Object Created   │ (query.py)
│  - source, dest         │
│  - hour, avoidances     │
└────────┬────────────────┘
         │
         ▼
┌─────────────────────────┐
│  QueryProcessor         │ (query_processor.py)
│  - Validates query      │
└────────┬────────────────┘
         │
         ▼
┌──────────────────────────────┐
│     PathFinder.find_paths()  │ (pathfinder.py)
│  ┌──────────────────────────┐│
│  │ dijkstra(...distance)    ││
│  │ dijkstra(...time @ hour) ││
│  └──────────────────────────┘│
└────────┬─────────────────────┘
         │
         ▼
┌─────────────────────────┐
│  Path Results           │ (2 Path objects)
│  - distance_path        │
│  - time_path            │
└────────┬────────────────┘
         │
         ▼
┌─────────────────────────┐
│  Formatted Output       │ (io_handler.py)
│  (console or file)      │
└─────────────────────────┘
```

---

## 🎯 Module Dependencies

```
main.py
  └── query_processor.py
      ├── query.py
      ├── pathfinder.py
      │   ├── core/graph.py
      │   └── core/path.py
      └── (io_handler.py)

data_generator.py
  ├── core/graph.py
  ├── constants.py
  └── helpers.py

evaluation_runner.py
  ├── performance_tester.py
  ├── test_cases.py
  ├── pathfinder.py
  └── io_handler.py
```

---

## 🚀 Compilation & Execution Flow

### Workflow 1: Interactive Query
```
1. main.py starts
2. Load/generate graph
3. Display menu
4. User enters query parameters
5. Create Query object
6. QueryProcessor.process_query(query, include_original=False)
  - Note: set `include_original=True` to compute unconstrained baseline paths for comparison (disabled by default for performance).
7. Display formatted results
8. Loop to step 3
```

### Workflow 2: Batch Processing
```
1. main.py starts
2. Load graph
3. Read queries from queries.txt
4. For each query:
   - Create Query object
   - QueryProcessor.process_query()
   - Write results to output
5. Generate summary report
```

### Workflow 3: Evaluation & Benchmarking
```
1. evaluation_runner.py executed
2. For each test scenario:
   - Generate/load graph
   - Create test queries
   - Measure performance_tester metrics
   - Record timing, memory, results
3. Compile comprehensive report
4. Output to file for technical report
```

---

## ✅ Design Principles Applied

| Principle | Implementation |
|-----------|----------------|
| **DRY** | Single Dijkstra, parameterized by weight function |
| **Separation of Concerns** | Graph ≠ Query ≠ PathFinding ≠ I/O |
| **Simplicity** | No intermediate classes; tuples for edges |
| **Testability** | Each module independently testable |
| **Scalability** | Adjacency list handles thousands of nodes efficiently |
| **Configurability** | Constants centralized in one file |
| **Clarity** | Method names describe intention; clear documentation |
| **No External Deps** | All code is pure Python stdlib |

---

## 📝 Summary

This architecture is **pragmatic, focused, and optimized** for the project's needs:
- ✅ Supports 10,000+ nodes efficiently
- ✅ Clean separation of concerns
- ✅ Easy to test and debug
- ✅ No code duplication
- ✅ Clear data flow
- ✅ Performance-oriented

The result: A maintainable codebase that demonstrates mastery of data structures, algorithms, and software engineering practices.
