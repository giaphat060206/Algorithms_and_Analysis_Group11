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
- No external libraries required
- Windows, Linux, and macOS supported

## Quick Start

```bash
python main.py
```

This starts interactive mode with a generated 4900-node graph.

### Other launch options

```bash
python main.py --batch
python main.py --graph data/graphs/graph_100.txt
python main.py --graph data/graphs/graph_5000.txt
```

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

Batch mode reads queries from `data/queries.txt`.

Example query format:

```json
{"source": 1, "destination": 10, "hour": 0, "avoid_nodes": [], "avoid_edges": []}
```

Each query may include:

- `source`
- `destination`
- `hour`
- `avoid_nodes`
- `avoid_edges`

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

## Edge Cases

- If `source == destination`, the result is a single-node path with `0` distance and `0` time.
- If no path exists, the program reports that the destination is unreachable.
- Invalid node, hour, or constraint values trigger an error and a retry prompt.

## Features

- 4900-node grid graph generation (`70 x 70`)
- Sparse road network simulation with edge removal
- Highway-style faster roads
- Distance and time optimization with Dijkstra's algorithm
- Node avoidance and edge avoidance
- Hourly travel-time variation to simulate rush hour behavior
- Support for graphs up to 10,000 nodes

## Testing and Evaluation

Run the test suite:

```bash
python -m pytest tests/
```

Or run the evaluation pipeline:

```bash
python evaluation/evaluation_runner.py
```

Expected evaluation outputs:

- `evaluation_results.json`
- `evaluation_report.txt`

## Project Structure

```text
algorithms/
  pathfinder.py
core/
  graph.py
  path.py
data/
  graph_generator.py
  data_loader.py
  queries.txt
query/
  query.py
  query_processor.py
utils/
  constants.py
  helpers.py
  io_handler.py
evaluation/
  evaluation_runner.py
  performance_tester.py
tests/
  test_algorithms.py
  test_queries.py
main.py
```

## Technical Notes

- Graph representation: adjacency list
- Pathfinding: Dijkstra's algorithm
- Time complexity: `O((V + E) log V)` with a min-heap
- Space complexity: `O(V)`
- Hour model: accumulated and wrapped with modulo `24`

## Troubleshooting

- **ModuleNotFoundError**: make sure you run commands from the project root.
- **Slow graph generation**: use a pre-generated graph file such as `data/graphs/graph_100.txt`.
- **Invalid node range**: check the displayed max node ID for the selected graph.
- **Unicode encoding errors**: run the evaluation output through a UTF-8 capable terminal or redirect it to a file.

## Demo Video

Insert your OneDrive or YouTube link here.

## Support

For questions, check the `docs/` folder or run the tests above to verify the installation.
