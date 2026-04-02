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

### **M1: Project Lead + Graph Generation**
**Primary:** Graph data structure, generation, validation  
**Secondary:** Report: Design section

#### Week 1 (Apr 2–8) — Setup & Foundation
- ✅ GitHub/folder structure setup (DONE — refactored architecture)
- ✅ Graph class implementation (DONE — using adjacency list)
- 🔲 Implement `GraphGenerator.generate_graph()`:
  - Grid-based placement (100×100 = 10,000 nodes)
  - Orthogonal edge connectivity (up, down, left, right)
  - Random edge removals (~10-15%)
  - Add highway edges (~1-2% long-range)
  - Assign distance weights (Euclidean + variation)
- 🔲 Write BFS connectivity checker
- 🔲 Verify graph generates without disconnected components

#### Week 2 (Apr 9–15) — Core Implementation
- 🔲 Complete graph generation for 10,000-node test graph
- 🔲 Save/load graph using `DataLoader`
- 🔲 Generate benchmark graphs (100, 1000, 5000 node versions)
- 🔲 Test graph structure correctness

#### Week 3 (Apr 16–22) — Full System + Evaluation
- 🔲 Run full system on 10,000-node graph
- 🔲 Fix any graph generation issues
- 🔲 **Write Technical Report: Design Section**
  - Graph representation (adjacency list rationale)
  - Grid-based generation strategy
  - Edge weight assignment
  - Complexity analysis for generation

#### Week 4 (Apr 23–29) — Evaluation + Report
- 🔲 Review report Design section for completeness
- 🔲 Support M4 with data interpretation
- 🔲 Final proof-read and consistency check

#### Final (Apr 30–May 3) — Polish & Submit
- 🔲 Final review and sign-off on Design section
- 🔲 Verify all graph files and data are included
- 🔲 Help package zip file

---

### **M2: Core Algorithm (Dijkstra's + Priority Queue)**
**Primary:** Dijkstra's algorithm, heap implementation  
**Secondary:** Report: Algorithm section

#### Week 1 (Apr 2–8) — Setup & Foundation
- 🔲 Research and document min-heap requirements
- 🔲 Implement custom min-heap (no external libraries)
  - Push, pop, decrease_key operations
  - Array/list-based implementation
- 🔲 Write comprehensive unit tests for heap:
  - Basic operations (push/pop)
  - Heap property maintenance
  - Edge cases (empty heap, single element)

#### Week 2 (Apr 9–15) — Core Implementation
- 🔲 Implement `PathFinder.dijkstra()`:
  - Core algorithm with custom heap
  - Handle weight_fn parameter
  - Shortest distance optimization
  - Shortest time optimization (by hour)
- 🔲 Test on small hand-crafted graphs with known optimal paths
- 🔲 Verify correctness of distance vs. time paths

#### Week 3 (Apr 16–22) — Full System + Evaluation
- 🔲 Run Dijkstra on full 10,000-node graph
- 🔲 Verify both distance and time paths compute correctly
- 🔲 Test different hours produce different time paths
- 🔲 **Write Technical Report: Algorithm Section**
  - Dijkstra's pseudocode
  - Heap implementation details
  - Design decisions (weight function approach)
  - Why parameterized weight vs. two separate algorithms

#### Week 4 (Apr 23–29) — Evaluation + Report
- 🔲 **Write Complexity Analysis:**
  - Time: O(V² + E) analysis
  - Space: O(V) for distances + O(V) for heap
  - Discuss optimization potential
  - Compare to standard heap-based approach O((V+E)logV)
- 🔲 Support benchmark data interpretation

#### Final (Apr 30–May 3) — Polish & Submit
- 🔲 Final review of Algorithm section
- 🔲 Verify code comments explain algorithm clearly
- 🔲 Ensure pseudocode matches implementation

---

### **M3: Query System + I/O + Avoid Logic**
**Primary:** Input parsing, output formatting, constraint handling  
**Secondary:** Report: Evaluation section

#### Week 1 (Apr 2–8) — Setup & Foundation
- 🔲 Design and document input format:
  - File format: `source destination hour avoid_nodes avoid_edges`
  - Interactive mode prompts
- 🔲 Implement `IOHandler.read_queries_from_file()`:
  - Parse queries.txt format
  - Handle `-` (no avoidances)
  - Create Query objects
- 🔲 Implement `IOHandler.format_result()`:
  - Clean terminal output format
  - Both distance and time paths displayed together

#### Week 2 (Apr 9–15) — Core Implementation
- 🔲 Implement constraint filtering in `PathFinder.dijkstra()`:
  - Skip avoided nodes during relaxation
  - Skip avoided edges during relaxation
  - O(1) set lookups for performance
- 🔲 Implement `IOHandler.write_result_to_console()`:
  - [Path 1 – Minimum Distance] header
  - [Path 2 – Minimum Travel Time] header
  - Route, distance, travel time per path
- 🔲 Test constraint logic with manual queries

#### Week 3 (Apr 16–22) — Full System + Evaluation
- 🔲 Test all query combinations:
  - No constraints
  - With avoided nodes only
  - With avoided edges only
  - Both constraints combined
  - Different hours (0, 7, 14, 19, 23)
- 🔲 Handle edge cases:
  - No path found → graceful error message
  - Source = destination → validation error
  - Avoided node is source/destination → conflict detection
  - Hour validation (clamp to 0-23)
- 🔲 **Begin Technical Report: Evaluation Section**
  - Test scenarios overview
  - Sample query execution (screenshots/formatted output)

#### Week 4 (Apr 23–29) — Evaluation + Report
- 🔲 **Complete Evaluation Section:**
  - Empirical results tables and comparisons
  - Multiple test scenarios documented
  - Benchmark data interpretation
  - Analysis of time vs. distance paths
  - Rush hour impact analysis

#### Final (Apr 30–May 3) — Polish & Submit
- 🔲 Final proofread of Evaluation section
- 🔲 Verify all test scenarios are properly explained
- 🔲 Check tables/charts are clear and labeled

---

### **M4: Testing + Benchmarking + Empirical Evaluation**
**Primary:** Test suite, performance measurement, empirical analysis  
**Secondary:** Report: Conclusion + AI appendix

#### Week 1 (Apr 2–8) — Setup & Foundation
- 🔲 Design graph generation validation plan
- 🔲 Create BFS connectivity checker (with M1)
- 🔲 Design empirical evaluation methodology:
  - Benchmark parameters (graph sizes, query types)
  - Measurement techniques (timing, memory)
  - Scenario matrix

#### Week 2 (Apr 9–15) — Core Implementation
- 🔲 Implement `PerformanceTester` methods:
  - `measure_pathfinding_time()` — runtime in ms
  - `measure_memory_usage()` — memory estimation
  - `run_scenario_benchmark()` — multiple queries
- 🔲 Create test graph sets (100, 1000, 5000, 10000 nodes)
- 🔲 Generate baseline measurements

#### Week 3 (Apr 16–22) — Full System + Evaluation
- 🔲 Begin comprehensive benchmarking:
  - **Graph Size Scaling:** 100 → 1000 → 5000 → 10000 nodes
  - **Query Type Variations:**
    - Simple queries (no constraints)
    - With node avoidance
    - With edge avoidance
    - Both constraints
  - **Hour Variations:** Test rush hour (8, 17) vs. off-peak (2, 12)
  - **Path Length Variations:** Short paths vs. long paths
- 🔲 Record all timing data in spreadsheet
- 🔲 Calculate statistics (avg, min, max, std dev)

#### Week 4 (Apr 23–29) — Evaluation + Report
- 🔲 Complete all benchmark experiments
- 🔲 **Write Technical Report: Conclusion Section**
  - Summary of what was implemented
  - System capabilities and limitations
  - Performance characteristics
  - Scalability observations (linear? quadratic?)
- 🔲 **Write AI Tools Appendix:**
  - Tools used (ChatGPT, Copilot, etc.)
  - Strategies and prompts examples
  - How outputs were validated/refined
  - Responsible AI usage discussion
  - Learning reflections

#### Final (Apr 30–May 3) — Polish & Submit
- 🔲 Verify video link works and is accessible
- 🔲 Ensure AI appendix meets rubric criteria
- 🔲 Double-check all empirical data is included and explained

---

### **M5: Integration + Code Quality + Video Lead**
**Primary:** main.py, code review, demo video  
**Secondary:** Report: Introduction + formatting

#### Week 1 (Apr 2–8) — Setup & Foundation
- 🔲 Set up report template in Google Docs:
  - Cover page (title, date, group members, IDs)
  - Table of contents
  - All required sections pre-created
- 🔲 Set up OneDrive shared folder for video
- 🔲 Create README.txt skeleton:
  - Setup instructions template
  - Run instructions template
  - Input/output format placeholders
- 🔲 Create queries.txt example file

#### Week 2 (Apr 9–15) — Core Implementation
- 🔲 Implement `main.py`:
  - Initialize graph (load or generate)
  - Parse command-line args (interactive vs. batch)
  - **Interactive mode:**
    - Prompt for source node
    - Prompt for destination node
    - Prompt for hour (0-23)
    - Prompt for avoided nodes/edges
  - **Batch mode:**
    - Read from queries.txt
    - Output results to file
  - Call QueryProcessor and display results
- 🔲 Test main.py end-to-end on small graph

#### Week 3 (Apr 16–22) — Full System + Evaluation
- 🔲 Verify main.py works with full 10,000-node graph
- 🔲 Conduct code review across all modules:
  - Naming consistency (snake_case for functions)
  - Comments clarity
  - Docstring completeness
  - Code style uniformity
- 🔲 **Write Technical Report: Introduction Section**
  - Project overview
  - Problem statement
  - Solution approach
  - Report structure

#### Week 4 (Apr 23–29) — Evaluation + Report
- 🔲 Coordinate demo video recording:
  - Schedule recording session with all 5 members
  - Plan script/talking points
  - Film:
    - Environment setup (Python version, file structure)
    - Running main.py with different query types
    - Showing a simple query (source → dest)
    - Showing a complex query (with constraints, different hours)
    - Displaying formatted output clearly
    - Explaining observed results and performance
  - All members must appear and speak
- 🔲 Edit video to under 10 minutes
- 🔲 Upload to OneDrive and get shareable link
- 🔲 **Final report formatting:**
  - Ensure consistent font, spacing, margins
  - Insert tables/diagrams clearly labeled
  - Proper references and citations
  - Page numbering (max 20 pages main content)

#### Final (Apr 30–May 3) — Polish & Submit
- 🔲 Final code review — ensure main.py runs cleanly
- 🔲 Update README.txt with:
  - Final setup instructions
  - Exact run commands
  - Video link
- 🔲 **Proofread entire report:**
  - Spelling and grammar
  - Section consistency
  - All rubric criteria addressed
  - Page count check (≤20 pages)
- 🔲 **Package everything into ZIP:**
  - main.py
  - All .py source files (core/, algorithms/, query/, data/, evaluation/, utils/, tests/)
  - README.txt
  - Technical report (PDF)
  - Link to video in README.txt
- 🔲 **Submit to Canvas** by May 3, 5:00 PM

---

## 📋 Weekly Checkpoints

### **End of Week 1 (Apr 8)** — Setup & Foundation
- ✅ Repository structure organized and up-to-date
- ✅ Heap implementation complete and tested
- ✅ Graph class and Node/Edge structures finalized
- ✅ Input format documented and parser skeleton written
- ✅ Report template ready with all sections
- ✅ README.txt skeleton created

### **End of Week 2 (Apr 15)** — Core Implementation
- ✅ 10,000-node graph fully generated
- ✅ Dijkstra's algorithm working correctly on test graphs
- ✅ Avoid nodes/edges logic implemented
- ✅ Output formatter working with clean terminal display
- ✅ main.py runs end-to-end with basic queries
- ✅ Travel time values assigned to all edges with realistic patterns

### **End of Week 3 (Apr 22)** — Full System + Evaluation
- ✅ Full system runs correctly on 10,000-node graph
- ✅ Both distance and time paths returned correctly per query
- ✅ Edge cases handled (no path, source=dest, etc.)
- ✅ Benchmark data collection underway
- ✅ Report: Design + Algorithm sections drafted
- ✅ Video rehearsal completed

### **End of Week 4 (Apr 29)** — Evaluation + Report
- ✅ All benchmark experiments completed
- ✅ Report 80-90% complete (all sections drafted)
- ✅ Theoretical complexity analysis written
- ✅ Demo video recorded, edited, uploaded with working link
- ✅ README.txt updated with video link and final instructions

### **Final (May 3)** — Polish & Submit
- ✅ Report finalized (20 pages max, all sections complete)
- ✅ All code runs cleanly from main.py
- ✅ ZIP file contains all required deliverables
- ✅ Submitted to Canvas before 5:00 PM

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
- ✅ Clearly explain graph representation (adjacency list)
- ✅ Describe Dijkstra's approach (parameterized weight function)
- ✅ Justify design choices (why this approach vs. alternatives)
- ✅ Analyze efficiency with clear assumptions

### **Theoretical & Empirical Evaluation** (8 points)
- ✅ Time complexity analysis (O notation)
- ✅ Space complexity analysis
- ✅ Empirical benchmarks (multiple scenarios)
- ✅ Sufficient test data (scales from 100 to 10,000 nodes)

### **AI Tool Usage** (4 points)
- ✅ Lists tools used
- ✅ Describes strategies & example prompts
- ✅ Explains output validation & refinement
- ✅ Addresses responsible/ethical use

### **Demo Video** (10 points)
- ✅ All members appear clearly
- ✅ Within 10-minute duration
- ✅ Shows environment setup, execution, evaluation clearly
- ✅ Fluent and well-organized presentation

### **Source Code** (5 points)
- ✅ Well-structured and organized
- ✅ Clear run instructions in README
- ✅ Runs without errors
- ✅ Meaningful naming and consistent style
- ✅ Supports scalability

### **Group Contribution** (5 points)
- ✅ All members actively participate
- ✅ Tasks completed on time
- ✅ Effective collaboration

---

## 🔑 Key Dates to Remember

| Date | Event | Responsible |
|------|-------|-------------|
| Apr 8 | Week 1 checkpoint — foundation complete | All |
| Apr 15 | Week 2 checkpoint — core implementation done | All |
| Apr 22 | Week 3 checkpoint — full system + benchmarks | All |
| Apr 29 | Week 4 checkpoint — report 80% complete + video filmed | All |
| May 2 | Final review tasks due | M1-M4 |
| May 3 (morning) | Final packaging and submission | M5 |
| **May 3 (5:00 PM)** | **HARD DEADLINE** | **Submit to Canvas** |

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

- **Weekly syncs:** Monday 10:00 AM (15 min standup)
- **GitHub commits:** Daily with clear commit messages
- **Report document:** Google Docs with comments enabled
- **Questions/blockers:** Immediate — don't wait for sync
- **Final week:** Daily check-ins (high-urgency mode)

Good luck! 🚀
