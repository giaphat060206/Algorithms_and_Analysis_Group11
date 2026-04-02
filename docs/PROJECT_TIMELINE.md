# Project Timeline & Member Responsibilities
## Smart Path Finder — Group Project
**Team Size:** 5 members  
**Deadline:** Sunday, May 3, 2026 at 5:00 PM  
**Duration:** 31 days (4 weeks + final push)

---

## 📅 Timeline Overview

| Period | Dates | Theme | Status |
|--------|-------|-------|--------|
| Week 1 | Apr 2–8 | **Setup & Foundation** | Current ✓ Refactored |
| Week 2 | Apr 9–15 | **Core Implementation** | Ready to start |
| Week 3 | Apr 16–22 | **Full System & Evaluation** | Planned |
| Week 4 | Apr 23–29 | **Evaluation & Report** | Planned |
| Final | Apr 30–May 3 | **Polish & Submit** | Planned |

---

## 👥 Member Roles & Responsibilities

### **M1: Graph & Data Structures**
**Coding Focus:** `core/graph.py`, `core/path.py`, `data/graph_generator.py`, `data/data_loader.py`  
**Report Section:** Design section

#### Week 1 (Apr 2–8) — Setup & Foundation
- ✅ Github repository creation (DONE)
- ✅ Graph class implementation (DONE — using adjacency list in `core/graph.py`)
- 🔲 **CODE:** Implement `Path` class in `core/path.py`
  - Methods: `__init__()`, `get_node_sequence()`, `__str__()`, `__repr__()`, `__bool__()`
  - File: `core/path.py`
- 🔲 **CODE:** Start `GraphGenerator` class in `data/graph_generator.py`
  - Stub methods: `generate_graph()`, `_add_nodes()`, `_add_edges()`, `_generate_edge_data()`, `_generate_travel_times()`
  - File: `data/graph_generator.py`
- 🔲 **CODE:** Create `DataLoader` class skeleton in `data/data_loader.py`
  - Stub methods: `save_graph()`, `load_graph()`, `export_for_evaluation()`
  - File: `data/data_loader.py`

#### Week 2 (Apr 9–15) — Core Implementation
- 🔲 **CODE:** Complete `GraphGenerator.generate_graph()` for 10,000-node grid-based graph
  - File: `data/graph_generator.py`
  - Implement: grid placement, orthogonal edges, random removals, highways
- 🔲 **CODE:** Implement `DataLoader.save_graph()` and `load_graph()`
  - File: `data/data_loader.py`
  - Support JSON serialization of adjacency list format
- 🔲 **CODE:** Generate and validate benchmark graphs (100, 1000, 5000 nodes)
  - Store in `data/` folder with naming: `graph_100.txt`, `graph_1000.txt`, `graph_5000.txt`, `graph_10000.txt`

#### Week 3 (Apr 16–22) — Full System + Evaluation
- 🔲 **CODE:** Enhance `data/graph_generator.py` with connectivity validation
  - Add BFS checker to verify no disconnected components
  - Add histogram of edge degrees for analysis
- 🔲 **CODE:** Complete graph generation and export for full 10,000-node graph
  - File: `data/graph_generator.py`, save outputs to `data/`
- 🔲 **REPORT:** Write Design section (graph representation, generation strategy, justification)
  - Coordinate with M4 for empirical generation metrics

#### Week 4 (Apr 23–29) — Evaluation + Report
- 🔲 **CODE:** Optimize `DataLoader` for large graphs if needed
  - File: `data/data_loader.py`
- 🔲 **REPORT:** Finalize Design section with complexity analysis
  - Graph generation time complexity: O(V + E)
  - Space complexity analysis

#### Final (Apr 30–May 3) — Polish & Submit
- 🔲 **CODE:** Final validation of all graph files and data integrity
- 🔲 **REPORT:** Proofread Design section

---

### **M2: Algorithms & Core Logic**
**Coding Focus:** `algorithms/pathfinder.py`, `utils/helpers.py`, `tests/test_algorithms.py`  
**Report Section:** Algorithm section

#### Week 1 (Apr 2–8) — Setup & Foundation
- 🔲 **CODE:** Implement min-heap data structure in `utils/helpers.py`
  - Functions: `MinHeap` class with `push()`, `pop()`, `peek()`, `decrease_key()`, `is_empty()`
  - File: `utils/helpers.py`
- 🔲 **CODE:** Create unit test suite for heap in `tests/test_algorithms.py`
  - Test basic operations, edge cases, heap property maintenance
  - File: `tests/test_algorithms.py`
- 🔲 **CODE:** Stub methods in `algorithms/pathfinder.py`
  - File: `algorithms/pathfinder.py`
  - Include method signatures for: `dijkstra()`, `find_shortest_distance_path()`, `find_shortest_time_path()`, `find_paths()`

#### Week 2 (Apr 9–15) — Core Implementation
- 🔲 **CODE:** Implement `PathFinder.dijkstra()` in `algorithms/pathfinder.py`
  - Full Dijkstra's algorithm using min-heap from `utils/helpers.py`
  - Handle parameterized weight function for distance vs. time
  - Support `avoid_nodes` and `avoid_edges` parameters
  - File: `algorithms/pathfinder.py`
- 🔲 **CODE:** Implement wrapper methods in `algorithms/pathfinder.py`
  - `find_shortest_distance_path()` — calls dijkstra with distance weight function
  - `find_shortest_time_path()` — calls dijkstra with time weight function
  - `find_paths()` — calls both and returns tuple
  - File: `algorithms/pathfinder.py`
- 🔲 **CODE:** Create algorithm test cases in `tests/test_algorithms.py`
  - Test on small graphs with known optimal paths
  - Verify weight function parameter handling
  - Test distance vs. time optimization
  - File: `tests/test_algorithms.py`

#### Week 3 (Apr 16–22) — Full System + Evaluation
- 🔲 **CODE:** Test Dijkstra on full 10,000-node graph
  - Verify both distance and time paths compute correctly
  - Test different hours produce different time paths (rush hour vs. off-peak)
  - File: `algorithms/pathfinder.py` (test runs via M5's main.py)
- 🔲 **CODE:** Add edge case handling in `algorithms/pathfinder.py`
  - No path exists → return None
  - Source = destination → handle gracefully
  - All constraints eliminate all paths → return None
- 🔲 **REPORT:** Write Algorithm section (pseudocode, heap details, design rationale)
  - Coordinate with M4 for complexity analysis
  - Document weight function approach effectiveness

#### Week 4 (Apr 23–29) — Evaluation + Report
- 🔲 **CODE:** Optimize heap implementation if needed in `utils/helpers.py`
  - Profile `decrease_key()` performance
  - Consider bucket-based optimization for range-limited weights
- 🔲 **REPORT:** Complete Algorithm section with complexity analysis
  - Time: O(V²) with array-based heap (vs. O((V+E)log V) with binary heap)
  - Space: O(V) for distances + O(V) for heap
  - Discuss tradeoffs

#### Final (Apr 30–May 3) — Polish & Submit
- 🔲 **CODE:** Final code review of `algorithms/pathfinder.py` and `utils/helpers.py`
  - Verify all edge cases handled
  - Ensure clean, well-commented code
- 🔲 **REPORT:** Proofread Algorithm section

---

### **M3: Query & Validation System**
**Coding Focus:** `query/query.py`, `query/query_processor.py`, `tests/test_queries.py`  
**Report Section:** Evaluation section

#### Week 1 (Apr 2–8) — Setup & Foundation
- 🔲 **CODE:** Implement `Query` class in `query/query.py`
  - Methods: `__init__()` (store source, destination, hour, avoid_nodes, avoid_edges)
  - Method: `is_valid()` (validate against graph)
  - Methods: `__str__()`, `__repr__()`
  - File: `query/query.py`
- 🔲 **CODE:** Design and document input format specification
  - Create `docs/QUERY_FORMAT.md` with file format: `source destination hour avoid_nodes avoid_edges`
  - Examples of valid/invalid queries
  - File: `docs/QUERY_FORMAT.md`
- 🔲 **CODE:** Stub `QueryProcessor` class in `query/query_processor.py`
  - Methods: `__init__()`, `process_query()`, `process_batch_queries()`
  - File: `query/query_processor.py`

#### Week 2 (Apr 9–15) — Core Implementation
- 🔲 **CODE:** Implement `QueryProcessor.process_query()` in `query/query_processor.py`
  - Validate query using `Query.is_valid()`
  - Call `PathFinder.find_paths()` if valid
  - Return result dict with paths and error handling
  - File: `query/query_processor.py`
- 🔲 **CODE:** Implement `QueryProcessor.process_batch_queries()` in `query/query_processor.py`
  - Process multiple queries from list
  - Return results for all queries
  - File: `query/query_processor.py`
- 🔲 **CODE:** Create comprehensive query tests in `tests/test_queries.py`
  - Test valid queries (distance, time, with constraints)
  - Test invalid queries (missing nodes, source=dest, bad hours)
  - Test constraint filtering (avoid nodes, avoid edges)
  - File: `tests/test_queries.py`

#### Week 3 (Apr 16–22) — Full System + Evaluation
- 🔲 **CODE:** Test all query combinations on 10,000-node graph
  - No constraints
  - With avoided nodes only
  - With avoided edges only
  - Both constraints combined
  - Different hours (0, 7, 14, 19, 23) to test rush hour variations
  - File: `tests/test_queries.py` (extended with full integration tests)
- 🔲 **CODE:** Add edge case handling in `query/query_processor.py`
  - No path found despite valid query → error message
  - Source = destination → validation error
  - Avoided node is source/destination → conflict detection
  - Hour validation and normalization (clamp to 0-23)
- 🔲 **REPORT:** Begin Evaluation section in report
  - Test scenarios overview
  - Sample query execution documentation
  - Screenshots/formatted output examples

#### Week 4 (Apr 23–29) — Evaluation + Report
- 🔲 **CODE:** Finalize constraint handling logic in `query/query_processor.py`
  - Ensure O(1) constraint lookups via set membership
  - Profile performance of constraint checking
- 🔲 **REPORT:** Complete Evaluation section
  - Empirical results tables comparing scenarios
  - Time vs. distance path analysis
  - Rush hour impact statistics
  - Different constraint combinations analysis

#### Final (Apr 30–May 3) — Polish & Submit
- 🔲 **CODE:** Final validation of all query types in `query/`
  - Ensure no edge cases are missed
- 🔲 **REPORT:** Proofread Evaluation section

---

### **M4: I/O & User Interface**
**Coding Focus:** `utils/io_handler.py`, `utils/constants.py`, `main.py`, `tests/test_edge_cases.py`  
**Report Section:** Introduction section + coordination with others

#### Week 1 (Apr 2–8) — Setup & Foundation
- 🔲 **CODE:** Define configuration constants in `utils/constants.py`
  - Graph size parameters (MIN/MAX nodes, default edges per node)
  - Distance and time ranges (MIN/MAX distance, MIN/MAX travel time)
  - File paths (data/, output/, test graph locations)
  - Output formatting (precision, separators, headers)
  - File: `utils/constants.py`
- 🔲 **CODE:** Create `IOHandler` class skeleton in `utils/io_handler.py`
  - Methods: `read_query_from_input()`, `write_result_to_console()`, `write_result_to_file()`, `format_result()`
  - File: `utils/io_handler.py`
- 🔲 **CODE:** Create `queries.txt` example input file
  - File: `data/queries.txt`
  - Include sample queries with and without constraints

#### Week 2 (Apr 9–15) — Core Implementation
- 🔲 **CODE:** Implement `IOHandler` methods in `utils/io_handler.py`
  - `read_query_from_input()` — interactive query input with prompts
  - `format_result()` — format path results cleanly
  - `write_result_to_console()` — display results to terminal
  - `write_result_to_file()` — save results to output file
  - File: `utils/io_handler.py`
- 🔲 **CODE:** Implement `main.py`
  - Initialize graph (load or generate)
  - Parse command-line arguments (interactive vs. batch mode)
  - **Interactive mode:** prompt user for source, destination, hour, avoidances
  - **Batch mode:** read from `queries.txt`, output results
  - File: `main.py`
- 🔲 **CODE:** Create input parsing edge case tests in `tests/test_edge_cases.py`
  - Valid/invalid node IDs
  - Valid/invalid hour values
  - Malformed avoidance sets
  - File: `tests/test_edge_cases.py`

#### Week 3 (Apr 16–22) — Full System + Evaluation
- 🔲 **CODE:** Test `main.py` end-to-end on 10,000-node graph
  - Interactive mode: manual queries produce correct output
  - Batch mode: reads queries.txt, produces output.txt
  - File: `main.py`
- 🔲 **CODE:** Enhance output formatting in `utils/io_handler.py`
  - Add visual separators between results
  - Add statistics summary (nodes visited, execution time if available)
  - Support human-readable output with clear headers
  - File: `utils/io_handler.py`
- 🔲 **CODE:** Edge case validation in `tests/test_edge_cases.py`
  - Constraints invalid before execution
  - Hour out of range handling
  - Large avoidance sets performance
  - File: `tests/test_edge_cases.py`

#### Week 4 (Apr 23–29) — Evaluation + Report
- 🔲 **CODE:** Finalize output formatting in `utils/io_handler.py`
  - Ensure consistent, clean formatting
  - Add optional verbose mode for debugging
  - File: `utils/io_handler.py`
- 🔲 **REPORT:** Write Introduction section
  - Project overview and problem statement
  - Solution approach summary
  - System components overview
  - Report structure

#### Final (Apr 30–May 3) — Polish & Submit
- 🔲 **CODE:** Final testing of `main.py` and `utils/io_handler.py`
  - Verify clean runs without errors
  - Ensure output is readable and properly formatted
- 🔲 **REPORT:** Update/finalize Introduction section

---

### **M5: Testing + Benchmarking + Report Coordination**
**Coding Focus:** `evaluation/`, `tests/test_graph.py`, `tests/test_edge_cases.py`, video lead  
**Report Section:** Conclusion section + AI appendix + overall coordination

#### Week 1 (Apr 2–8) — Setup & Foundation
- 🔲 **CODE:** Create graph validation tests in `tests/test_graph.py`
  - Node count validation
  - Edge count vs. expected density
  - Edge weight range validation (distances in valid range)
  - Adjacency list structure validation
  - File: `tests/test_graph.py`
- 🔲 **CODE:** Design benchmark scenarios and create skeleton in `evaluation/test_cases.py`
  - Small graph scenarios (100 nodes)
  - Medium graph scenarios (1000 nodes)
  - Large graph scenarios (5000, 10000 nodes)
  - File: `evaluation/test_cases.py`
- 🔲 **CODE:** Create `evaluation/performance_tester.py` skeleton
  - Methods: `measure_pathfinding_time()`, `measure_memory_usage()`, `run_scenario_benchmark()`
  - File: `evaluation/performance_tester.py`
- 🔲 Setup report template (Google Docs or shared document)
  - All 5 members start contributing to sections

#### Week 2 (Apr 9–15) — Core Implementation
- 🔲 **CODE:** Implement `PerformanceTester` in `evaluation/performance_tester.py`
  - `measure_pathfinding_time()` — time queries in milliseconds using `time.time()`
  - Measure multiple runs, calculate average/min/max/std_dev
  - `run_scenario_benchmark()` — run all queries in a scenario and collect metrics
  - File: `evaluation/performance_tester.py`
- 🔲 **CODE:** Create test scenarios in `evaluation/test_cases.py`
  - Define query sets for each graph size
  - Define constraint combinations to test
  - Define hour variations (rush hour vs. off-peak)
  - File: `evaluation/test_cases.py`
- 🔲 **CODE:** Implement `EvaluationRunner` in `evaluation/evaluation_runner.py`
  - `run_full_evaluation()` — orchestrate all benchmarks
  - `run_complexity_analysis()` — run tests on different graph sizes
  - `run_scalability_tests()` — test with 100, 1000, 5000, 10000 nodes
  - `compile_results()` — collect metrics into structured output
  - File: `evaluation/evaluation_runner.py`

#### Week 3 (Apr 16–22) — Full System + Evaluation
- 🔲 **CODE:** Run comprehensive benchmarks via `evaluation/evaluation_runner.py`
  - **Graph Size Scaling:** 100 → 1000 → 5000 → 10000 nodes
  - **Query Type Variations:**
    - Simple queries (no constraints)
    - With node avoidance (varying avoidance set sizes)
    - With edge avoidance
    - Both constraints combined
  - **Hour Variations:** Test rush hour (hours 7, 8, 17, 18) vs. off-peak (hours 2, 12, 22)
  - **Path Length Variations:** Analyze short vs. long paths
  - File: `evaluation/evaluation_runner.py` (run this via M4's main.py or standalone)
- 🔲 **CODE:** Collect all benchmark data and save to `evaluation/results/`
  - CSV files with scenario results
  - Calculation of statistics (avg, min, max, std_dev per scenario)
  - File: `evaluation/results/` (create as needed)
- 🔲 **REPORT:** Begin Conclusion section with performance observations
  - Note key findings from benchmarks
  - Identify scalability patterns

#### Week 4 (Apr 23–29) — Evaluation + Report
- 🔲 **CODE:** Generate summary statistics and analysis from `evaluation/results/`
  - Calculate empirical time complexity trends
  - Analyze constraint overhead (impact on performance)
  - Analyze hour impact (do rush hours significantly affect path time?)
  - File: `evaluation/` (analysis results)
- 🔲 **CODE:** Finalize evaluation data collection
  - Ensure all scenarios have complete data
  - No benchmark gaps
- 🔲 **REPORT:** Complete Conclusion section
  - Summary of implementation
  - System capabilities and limitations
  - Empirical performance characteristics
  - Scalability observations
- 🔲 **REPORT:** Write AI Tools Appendix
  - List tools used (ChatGPT, Copilot, etc.) with links/versions
  - Describe strategies and example prompts
  - Explain how outputs were validated and refined
  - Address responsible/ethical AI usage
  - Include learning reflections from AI-assisted development

#### Final (Apr 30–May 3) — Polish & Submit
- 🔲 **CODE:** Final validation of all test and evaluation code
  - Ensure `evaluation_runner.py` produces clean output
  - All benchmarks complete successfully
- 🔲 **VIDEO:** Coordinate demo video recording
  - Schedule all 5 members
  - Script walkthrough: setup → running main.py → sample queries → performance results
  - All members must appear and explain their contributions
  - Film environment setup, code execution, output clarity
  - Edit to under 10 minutes
  - Upload to OneDrive and get shareable link
  - Share link in README.txt
- 🔲 **REPORT:** Final proofreading and formatting
  - Ensure all sections (Intro, Design, Algorithm, Evaluation, Conclusion, AI Appendix) are complete
  - Consistent formatting, proper references
  - Page count within limits

---

## 📋 Weekly Checkpoints

### **End of Week 1 (Apr 8)** — Setup & Foundation
- ✅ M1: `core/path.py` and graph generation stubs complete
- ✅ M2: Min-heap implemented and tested in `utils/helpers.py`
- ✅ M3: `Query` class implemented in `query/query.py`
- ✅ M4: Constants and I/O handler stubs in `utils/`, `queries.txt` example created
- ✅ M5: Test graph validation suite started in `tests/test_graph.py`, evaluation scenarios defined
- ✅ Report template ready with sections assigned

### **End of Week 2 (Apr 15)** — Core Implementation
- ✅ M1: 10,000-node graph generated, `DataLoader` working for save/load
- ✅ M2: `PathFinder.dijkstra()` fully implemented in `algorithms/pathfinder.py`, tested on small graphs
- ✅ M3: `QueryProcessor` working in `query/query_processor.py`, test suite in `tests/test_queries.py`
- ✅ M4: `main.py` runs interactively and batch mode end-to-end (on small graph)
- ✅ M5: `PerformanceTester` implemented in `evaluation/performance_tester.py`, baseline measurements collected
- ✅ All members have working, tested code in their assigned files

### **End of Week 3 (Apr 22)** — Full System + Evaluation
- ✅ M1: Full 10,000-node graph validated, no disconnected components, edge degree histogram generated
- ✅ M2: Dijkstra tested on 10,000-node graph for distance and time optimization, edge cases handled
- ✅ M3: All query combinations tested (constraints, hours, invalid inputs) on full graph
- ✅ M4: Main.py runs cleanly on 10,000-node graph, output formatting finalized
- ✅ M5: Comprehensive benchmarks running on multiple graph sizes, results being collected
- ✅ Report sections 50%+ complete (Design, Algorithm, Introduction drafted)

### **End of Week 4 (Apr 29)** — Evaluation + Report
- ✅ M1: Graph generation complete with complexity analysis
- ✅ M2: Algorithm complexity analysis and optimization discussion complete
- ✅ M3: All query scenarios tested and documented with statistics
- ✅ M4: Final I/O formatting complete, README.txt drafted with video link
- ✅ M5: All benchmarks complete with statistics, Conclusion section written, AI Appendix drafted
- ✅ Report sections 80-90% complete, all code working correctly
- ✅ Demo video filmed and uploaded

### **Final (May 3)** — Polish & Submit
- ✅ All code runs cleanly without errors on 10,000-node graph
- ✅ Report fully proofread and formatted (≤20 pages)
- ✅ Video link verified and accessible
- ✅ ZIP file packaged with all deliverables
- ✅ Submitted to Canvas by 5:00 PM

---

## 📊 Deliverables Checklist

### **Code Files** (in ZIP)
- ✅ main.py (entry point)
- ✅ core/graph.py (Graph data structure)
- ✅ core/path.py (Path result object)
- ✅ algorithms/pathfinder.py (Dijkstra's + PathFinder)
- ✅ query/query.py (Query class)
- ✅ query/query_processor.py (QueryProcessor)
- ✅ data/graph_generator.py (Graph generation)
- ✅ data/data_loader.py (File I/O)
- ✅ utils/constants.py (Configuration)
- ✅ utils/helpers.py (Utility functions)
- ✅ utils/io_handler.py (I/O handler)
- ✅ evaluation/performance_tester.py (Benchmarking)
- ✅ evaluation/test_cases.py (Test definitions)
- ✅ evaluation/evaluation_runner.py (Evaluation orchestration)
- ✅ tests/ (All unit tests)

### **Documentation** (in ZIP)
- ✅ README.txt (setup, run instructions, video link)
- ✅ technical_report.pdf (20 pages max)
  - Member & Contribution
  - Design of data structures & algorithms
  - Theoretical evaluation (complexity)
  - Empirical evaluation (benchmarks)
  - Conclusion
  - Appendix: AI Tool Usage

### **Multimedia**
- ✅ Demo video (≤10 min, all members appear, on OneDrive)

---

## 🎯 Success Criteria (from Rubric)

### **Design & Algorithm Section** (8 points)
- ✅ M1 clearly explains graph representation (adjacency list) in `core/graph.py`, `data/graph_generator.py`, documented in Design section
- ✅ M2 describes Dijkstra's approach with parameterized weight function, documented with pseudocode
- ✅ Both M1 & M2 justify design choices vs. alternatives
- ✅ Both analyze efficiency with clear complexity assumptions

### **Theoretical & Empirical Evaluation** (8 points)
- ✅ M2 provides time and space complexity analysis (O notation)
- ✅ M5 collects empirical benchmarks across multiple graph sizes (100 → 10,000 nodes)
- ✅ M5 tests multiple scenarios (constraints, hours, path types) with sufficient data
- ✅ M4 & M5 document results clearly with statistics and analysis

### **AI Tool Usage** (4 points)
- ✅ M5 lists all tools used in AI Appendix with references
- ✅ M5 describes specific strategies and example prompts
- ✅ M5 explains how outputs were validated and refined
- ✅ M5 addresses responsible/ethical use of AI in development

### **Demo Video** (10 points)
- ✅ All 5 members appear clearly on camera
- ✅ M4 leads video production; M5 coordinates
- ✅ Video within 10-minute duration
- ✅ Shows environment setup, running `main.py`, executing queries, displaying results
- ✅ Members explain their contributions and system performance
- ✅ Fluent, well-organized presentation

### **Source Code** (5 points)
- ✅ Well-structured modules (core/, algorithms/, query/, data/, utils/, tests/, evaluation/)
- ✅ M4 maintains clear run instructions in README.txt
- ✅ All code in `main.py` and individual modules runs without errors
- ✅ Meaningful naming (snake_case), consistent style across all files
- ✅ Supports scalability (tested from 100 to 10,000 nodes)

### **Group Contribution** (5 points)
- ✅ All 5 members actively code every week (not just supervise)
- ✅ Clear task division: M1 (graph), M2 (algorithm), M3 (query), M4 (I/O), M5 (testing)
- ✅ No overlapping code ownership (specific files per member)
- ✅ Tasks completed on time per weekly checkpoints
- ✅ Effective collaboration via GitHub and shared documents

---

## 🔑 Key Dates to Remember

| Date | Event | All Members | Specific |
|------|-------|-------------|----------|
| Apr 8 | Week 1 checkpoint | Sync-up meeting | M1: graph gen complete; M2: heap tested; M3: Query working; M4: I/O handler draft; M5: test scenarios defined |
| Apr 15 | Week 2 checkpoint | Sync-up meeting | M1: 10K graph ready; M2: Dijkstra working; M3: QueryProcessor working; M4: main.py functional; M5: benchmarking started |
| Apr 22 | Week 3 checkpoint | Sync-up meeting + Report review | M1-M2: Full system tests passing; M3-M4: End-to-end testing done; M5: benchmarks on all graph sizes; Report 50% done |
| Apr 29 | Week 4 checkpoint | Final review meeting | All: Code complete + tested; M5: Video filmed + uploaded; Report 80% done |
| May 2 | Final pre-submission review | All members sign-off | M1-M5: Final code review of assigned files; M5: Package ZIP file |
| May 3 (morning) | Final submission prep | Coordinated by M4/M5 | Last fixes, final documentation, README.txt finalized |
| **May 3 (5:00 PM)** | **HARD DEADLINE** | **SUBMIT TO CANVAS** | **ZIP file + report PDF + video link** |

---

## 💡 Tips for Success

1. **Start immediately** — Don't delay. 31 days goes fast.
2. **Communicate weekly** — Sync up every Monday on progress
3. **Test continuously** — Don't wait until Week 3 to test everything
4. **Document as you go** — Don't leave report writing to the last week
5. **Backup early and often** — Use GitHub/OneDrive consistently
6. **Divide and conquer** — Stick to your primary role but help teammates when blocked
7. **Quality over features** — It's better to have 1 fully working system than 3 half-baked ideas
8. **Peer review code** — M5's code review in Week 3 is critical
9. **Plan the video early** — Filming can take multiple attempts; schedule time

---

## 📞 Communication Protocol

### **Weekly Sync Meetings** — Every Monday 10:00 AM (15-30 min standup)
- **Go around the room:** Each member (M1-M5) reports:
  1. What they completed last week in their assigned files
  2. Testing results and any blockers
  3. Plan for this week
- **Integration check:** Does M2's heap work with M4's I/O loading? Do M3's queries work with M1's graphs?
- **If blocked:** Discuss immediately; don't wait for next week

### **Daily GitHub Commits** — Push meaningful work daily
- Commit message includes file path: "M1: Implement _generate_travel_times() in graph_generator.py"
- Use branch: `feature/<member-name>` or `feature/<component-name>`
- Push to origin daily (at least by end of workday)

### **Code Review Protocol** — M5 collects snippets for integration check
- After each member finishes a major method, push to their branch
- M5 does lightweight review: "Does this integrate with other modules?"
- Share integration feedback in team chat/email

### **Report Document** — Google Docs with real-time editing
- M1-M5 write their sections simultaneously
- Section owners: M1 (Design), M2 (Algorithm), M4 (Introduction), M3 (Evaluation), M5 (Conclusion + AI Appendix)
- Comments enabled for peer review

### **Escalation Protocol** — Immediate communication for blockers
- If member is stuck (algo bug, file I/O issue, merge conflict): ping group immediately
- Don't block for more than 2 hours without help
- Use Discord/WhatsApp for urgent questions

### **Bug/Integration Issues**
- Post in group chat with: file name, error message, what you tried
- At least 1 other member responds within 4 hours
- Final week (Apr 30–May 3): Response within 1 hour (high-urgency mode)

### **Final Week (Apr 30–May 3)** — Daily standup + push
- 9:00 AM daily: 5-min standup call (check if anyone is stuck)
- End of day: All push their latest code
- One unified branch by May 3 morning for final testing

### **Document Checklist** — Before May 3
- [ ] All Python files (.py) have docstrings and comments
- [ ] All test files run without errors
- [ ] README.txt has clear setup/run instructions
- [ ] Report sections peer-reviewed by at least 1 other member
- [ ] Video is uploaded and link is shared

Good luck! 🚀
