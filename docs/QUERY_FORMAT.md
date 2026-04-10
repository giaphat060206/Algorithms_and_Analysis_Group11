# Query Input Format Specification

## Overview
This document defines the standard input format for batch processing queries in the Smart Path Finder system. The input will be read from a text file (e.g., `queries.txt`).

## Data Format
Each line in the text file represents a single query. The parameters must be separated by a **single space**. 

The format for each line is:
`[source] [destination] [hour] [avoid_nodes] [avoid_edges]`

### Fields Description
1. **`source`** (int): The ID of the starting node. *(Required)*
2. **`destination`** (int): The ID of the destination node. *(Required)*
3. **`hour`** (int): The departure hour, ranging from `0` to `23`. *(Required)*
4. **`avoid_nodes`** (string): A comma-separated list of node IDs to avoid (e.g., `500,1203`). If there are no nodes to avoid, use a single hyphen `-`. *(Optional)*
5. **`avoid_edges`** (string): A comma-separated list of edges to avoid. Each edge is represented by two node IDs joined by a hyphen (e.g., `500-501,1203-1204`). If there are no edges to avoid, use a single hyphen `-`. *(Optional)*

---

## Examples

### 1. Simple Query (No constraints)
Find a route from node 42 to node 7500 at 14:00 (2 PM).
    42 7500 14 - -

### 2. Query with Avoided Nodes
Find a route from node 10 to node 250 at 8:00 AM, avoiding nodes 15, 20, and 99.
    10 250 8 15,20,99 -

### 3. Query with Avoided Edges
Find a route from node 10 to node 250 at 18:00 (6 PM), avoiding the road between 15-16 and 20-21.
    10 250 18 - 15-16,20-21

### 4. Query with Both Nodes and Edges Avoided
Find a route from node 5 to node 900 at 9:00 AM, avoiding node 404 and the edge 50-51.
    5 900 9 404 50-51

---

## Invalid Queries (For Testing)
The following examples highlight queries that should be caught and handled by the validation logic:
* `42 42 10 - -` *(Error: Source and destination are the same)*
* `10 20 25 - -` *(Error: Hour must be between 0 and 23)*
* `99999 10 8 - -` *(Error: Assuming node 99999 does not exist in the graph)*
* `10 20 14 99999 -` *(Error: Avoid node 99999 does not exist in the graph)*
* `10 20 14 - 88888-99999` *(Error: Avoid edge (88888, 99999) has endpoints that do not exist)*