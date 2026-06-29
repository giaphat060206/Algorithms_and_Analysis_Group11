# Smart Path Finder

Algorithms & Analysis 2026A undergraduate project.

A Python pathfinding system that computes both the shortest-distance route and the fastest-time route on a road-style graph with hourly travel times, node avoidance, and edge avoidance.

## Overview

The program provides two answers for each query:

- **Shortest Distance Path**: minimizes total distance.
- **Fastest Time Path**: minimizes total travel time using traffic-aware hourly weights.

Both paths use an **accumulated hour model**, so travel time affects the hour used for the next road segment.

## Requirements

- Python 3.7 or higher
- No external libraries required (all built-in)
- Windows, Linux, and macOS supported

## Quick Start

```bash
python main.py
```

This starts interactive mode with a generated 4,900-node graph. No additional setup required — all code is self-contained.

### Other Launch Options

```bash
python main.py --batch                                    # Batch mode from data/queries.txt
python main.py --graph data/graphs/graph_100.txt          # Interactive with 100-node graph
python main.py --graph data/graphs/graph_961.txt          # Interactive with 961-node graph (31×31)
python main.py --graph data/graphs/graph_4900.txt         # Interactive with 4,900-node graph (70×70)
python main.py --graph data/graphs/graph_10000.txt        # Interactive with 10,000-node graph (100×100)
```

### Custom Graph Size

To use a different graph size:

1. **Change the default size** — Edit `utils/constants.py` and update `DEFAULT_NUM_NODES` to a perfect square (e.g., `100`, `961`, `4900`, `10000`).

2. **Add a new benchmark size** — Edit `data/generate_benchmarks.py` and add your size to `BENCHMARK_SIZES` (must be a perfect square).

> **Note:** The graph generator only accepts perfect square node counts because it builds a square grid.

## Modes

### Interactive Mode

The program prompts for one field at a time:

| Field | Description | Example |
| --- | --- | --- |
| Source node ID | Required integer node ID | `1` |
| Destination node ID | Required integer node ID | `10` |
| Hour | Optional, default `0` | `8` |
| Nodes to avoid | Optional comma-separated node IDs | `2,5,15` |
| Edges to avoid | Optional list of `(from_node,to_node)` pairs | `(5,10),(20,25)` |

Special commands:

- Type `quit` or `exit` at any prompt to stop the program.

Example session:

```text
Source node ID (0-4899): 1
Destination node ID (0-4899): 100
Hour (0-23, default=0): 8
Nodes to avoid (comma-separated integers 0-4899, or leave blank): 50,60
Edges to avoid (unlimited, e.g., (5,10) or (5,10),(20,25), or leave blank): (50,51)
```

### Batch Mode

Batch mode reads queries from `data/queries.txt`. The file uses a pipe-delimited format.

Example query format:

```
source destination | avoid_nodes | avoid_edges
```

Each query may include:
- `source` and `destination` (required)
- `hour` (optional, appended to source line: `source destination hour | avoid_nodes | avoid_edges`)
- `avoid_nodes` (comma-separated node IDs, or leave blank)
- `avoid_edges` (comma-separated `(from,to)` pairs, or leave blank)

Example `queries.txt`:
```
# Basic query (no constraints)
1 2 | |

# Avoid one node
1 4 | 3 |

# Avoid multiple nodes
1 6 | 3,4,5 |

# Avoid one edge
1 6 | | (2,3)

# Avoid both nodes and edges
2 5 | 3,4 | (2,3),(4,5)

# Source equals destination (edge case)
1 1 | |
```

## Output

For each query, the system prints two paths:

```text
Shortest Distance Path (minimizes distance):
Optimization: Distance
Hour Model: Accumulated
Path: 1 -> 2 -> 3 -> 4
Total Distance: 542.50 units
Total Travel Time: 89.25 minutes

Fastest Time Path (minimizes realistic travel time):
Optimization: Time
Hour Model: Accumulated
Path: 1 -> 5 -> 3 -> 4
Total Distance: 612.30 units
Total Travel Time: 78.50 minutes
```

### Output Fields Explained

| Field | Description |
|---|---|
| **Optimization** | Which metric was optimized (Distance or Time) |
| **Hour Model** | How hours are calculated — Accumulated means hour changes as you travel (realistic) |
| **Path** | Sequence of nodes from source to destination |
| **Total Distance** | Sum of all edge distances (units) |
| **Total Travel Time** | Sum of all edge travel times (minutes) |

## Edge Cases

- If `source == destination`, the result is a single-node path with `0` distance and `0` time.
- If no path exists, the program reports that the destination is unreachable (may happen with blocking constraints or a disconnected graph).
- Invalid node, hour, or constraint values trigger an error and a retry prompt.

### Batch Mode Output Example

```text
========================================================================
Query 1:
  Shortest Distance Path (minimizes distance):
  Optimization: Distance
  Path: 1 -> 2 -> 3
  Total Distance: 100.50 units
  Total Travel Time: 45.00 minutes

  Fastest Time Path (minimizes realistic travel time):
  Optimization: Time
  Path: 1 -> 5 -> 3
  Total Distance: 120.00 units
  Total Travel Time: 40.00 minutes
------------------------------------------------------------------------
========================================================================
```

## Features

### Graph Generation
- Generates 4,900-node grid graph (`70 × 70` perfect square)
- Simulates realistic road network with:
  - 25% edge removal probability (creates sparse areas)
  - 15% highway probability (faster roads)
- Each edge has distance and 24 hourly travel times
- Hourly times vary to simulate rush hour effects
- Supports graphs up to 10,000 nodes

### Pathfinding Algorithms
- Dijkstra's algorithm with flexible weight functions
- Distance-optimized version (minimizes total distance)
- Time-optimized version (minimizes realistic travel time)
- Both use accumulated hour model for realism
- `QueryProcessor.process_query(query, include_original=False)` skips baseline path computation unless comparison output is needed. Set `include_original=True` to populate `original_distance_path` and `original_time_path`.

### Constraints
- Avoid specific nodes (blocks all paths through that node)
- Avoid specific edges (blocks individual roads)
- Unlimited number of constraints supported
- Gracefully handles infeasible constraints

### Dynamic Validation
- Shows actual node ID ranges in prompts
- Validates input before processing
- Prevents invalid node/hour values

## Testing and Evaluation

Install the test dependency:

```bash
pip install pytest
```

Run the full test suite:

```bash
python -m pytest tests/
```

Run individual test files:

```bash
python -m pytest tests/test_algorithms.py
python -m pytest tests/test_queries.py
```

The test suite includes 57+ comprehensive tests covering:
- Basic pathfinding
- Constraint handling
- Edge cases
- Hour variations

### Performance Evaluation

Run the evaluation pipeline:

```bash
python evaluation/evaluation_runner.py
```

This tests the system across multiple scenarios:
- Small graphs (100 nodes)
- Medium graphs (1,000 nodes)
- Large graphs (5,000–10,000 nodes)

Expected outputs:
- `evaluation/results/evaluation_results_*.json`
- `evaluation/results/evaluation_report_*.txt`

## Project Structure

```text
algorithms/
  └── pathfinder.py          # Dijkstra implementation
core/
  ├── graph.py               # Graph data structure
  └── path.py                # Path representation
data/
  ├── graph_generator.py     # Graph generation
  ├── generate_benchmarks.py # Script for graph generation
  ├── data_loader.py         # Graph I/O
  └── queries.txt            # Sample batch queries
docs/
  ├── FILE_ARCHITECTURE.md
  ├── PROJECT_TIMELINE.md
  └── QUERY_FORMAT.md
query/
  ├── query.py               # Query representation
  ├── query_processor.py     # Query processing
  └── test_cases.py          # Scenario definitions
utils/
  ├── constants.py           # Configuration
  ├── helpers.py             # MinHeap implementation
  └── io_handler.py          # I/O & formatting
evaluation/
  ├── analyze_results.py     # Result analysis
  ├── evaluation_runner.py   # Benchmarking
  ├── export_results_to_csv.py
  ├── performance_tester.py  # Performance measurement
  ├── test_cases.py          # Scenario definitions
  └── results/               # Generated reports and CSVs
tests/
  ├── test_algorithms.py     # Unit tests
  ├── test_edge_cases.py     # Integration & edge case tests
  ├── test_evaluation.py
  ├── test_examples.py
  ├── test_graph.py
  ├── test_quick.py
  ├── test_queries.py        # Query tests
  └── test_time_dependent.py # Time-dependent pathfinding tests
main.py                       # Entry point
```

## Technical Notes

### Data Structures
- **Graph**: Adjacency list representation — dict of `node_id → list of neighbors`, each neighbor: `(neighbor_id, distance, [hourly_times])`
- **Priority Queue**: Custom MinHeap implementation used by Dijkstra's algorithm
- **Path**: Object containing nodes, distance, time, and optimization type

### Algorithms
- **Dijkstra's Algorithm** with parameterized weight function for distance vs time
- Time complexity: $O((V + E) \log V)$ with MinHeap
- Space complexity: $O(V)$

### Hour Model
- **Accumulated Hours** (both paths): Start at query hour, hours update as you travel
- Hour = hour + travel_time for each leg
- Wraps around: if hour reaches 24+, use modulo 24
- Reflects realistic changing traffic conditions

## Troubleshooting

| Issue | Solution |
|---|---|
| **ModuleNotFoundError** | Make sure you run commands from the project root directory. |
| **Slow graph generation** | Use a pre-generated graph file: `python main.py --graph data/graphs/graph_100.txt` (fastest) or `graph_961.txt` (fast). |
| **Invalid node range errors** | Check the displayed max node ID for the selected graph (should be one less than node count). |
| **Unicode encoding errors** | Ensure terminal supports UTF-8 or redirect output: `python evaluation/evaluation_runner.py > output.txt`. |
| **Graph takes long to generate** | First run generates a 4,900-node graph (~1–2 seconds). Subsequent runs are faster. Use pre-generated graph files for quicker startup. |

## Demo Video

Link: https://rmiteduau-my.sharepoint.com/:v:/g/personal/s4106116_rmit_edu_vn/IQB7iy8kSChMQacjCYJNH4MDAcgyZIbVBmFHTfUpW0PIC8Y?e=PanVwd
