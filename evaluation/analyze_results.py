"""
Script 2: Analyze scenario CSVs in evaluation/results/ and generate summary analysis
- Empirical time complexity trends
- Constraint overhead
- Hour impact
Saves results to evaluation/analysis_summary.txt
"""
import os
import csv
import glob
import statistics

RESULTS_DIR = "evaluation/results/"
OUTPUT_FILE = "evaluation/analysis_summary.txt"

# Auto-clear analysis summary before analysis
if os.path.exists(OUTPUT_FILE):
    try:
        os.remove(OUTPUT_FILE)
    except Exception as e:
        print(f"Warning: Could not delete {OUTPUT_FILE}: {e}")

def parse_csv_stats(csv_path):
    stats = {}
    with open(csv_path) as f:
        reader = csv.reader(f)
        rows = list(reader)
    for row in rows:
        if len(row) == 2 and row[0] in {"avg", "min", "max", "std_dev", "memory", "num_queries"}:
            stats[row[0]] = float(row[1])
    return stats

def extract_metadata(filename):
    # Example: avoid_nodes_3_1000_rush_hour_8_short_paths.csv
    base = os.path.splitext(os.path.basename(filename))[0]
    meta = {"name": base}
    # Detect graph size
    for size in [10000, 5000, 1000, 100]:
        if str(size) in base:
            meta["graph_size"] = size
            break
    # Detect constraints
    if base.startswith("constraints_"):
        meta["constraint"] = True
    else:
        meta["constraint"] = False
    # Detect hour period
    if base.startswith("hourly_"):
        meta["period"] = "rush_hour"
    else:
        meta["period"] = "non_rush"
    return meta

def analyze():
    csv_files = glob.glob(os.path.join(RESULTS_DIR, "*.csv"))
    all_stats = []
    for csvf in csv_files:
        stats = parse_csv_stats(csvf)
        meta = extract_metadata(csvf)
        stats.update(meta)
        all_stats.append(stats)
    # --- Empirical time complexity trends ---
    by_size = {}
    for s in all_stats:
        size = s.get("graph_size")
        if size:
            by_size.setdefault(size, []).append(s["avg"])
    complexity_lines = ["Empirical Time Complexity (avg ms/query):"]
    for size in sorted(by_size):
        avg = statistics.mean(by_size[size])
        complexity_lines.append(f"  Graph size {size}: {avg:.2f} ms")
    # --- Constraint overhead ---
    with_c = [s["avg"] for s in all_stats if s.get("constraint")]
    no_c = [s["avg"] for s in all_stats if not s.get("constraint")]
    constraint_lines = ["Constraint Overhead:"]
    if with_c and no_c:
        constraint_lines.append(f"  With constraints: {statistics.mean(with_c):.2f} ms")
        constraint_lines.append(f"  No constraints: {statistics.mean(no_c):.2f} ms")
        constraint_lines.append(f"  Overhead: {statistics.mean(with_c) - statistics.mean(no_c):.2f} ms")
    else:
        constraint_lines.append("  Not enough data for comparison.")
    # --- Hour impact ---
    rush = [s["avg"] for s in all_stats if s.get("period") == "rush_hour"]
    nonrush = [s["avg"] for s in all_stats if s.get("period") == "non_rush"]
    hour_lines = ["Hour Impact:"]
    if rush and nonrush:
        hour_lines.append(f"  Rush hour: {statistics.mean(rush):.2f} ms")
        hour_lines.append(f"  Non-rush: {statistics.mean(nonrush):.2f} ms")
        hour_lines.append(f"  Difference: {statistics.mean(rush) - statistics.mean(nonrush):.2f} ms")
    else:
        hour_lines.append("  Not enough data for comparison.")
    # --- Write summary ---
    with open(OUTPUT_FILE, "w") as f:
        f.write("\n".join(complexity_lines + [""] + constraint_lines + [""] + hour_lines))
    print(f"Analysis written to {OUTPUT_FILE}")

if __name__ == "__main__":
    analyze()
