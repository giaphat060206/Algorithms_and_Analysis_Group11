"""
Script 1: Export scenario results from evaluation_results.json to per-scenario CSV files in evaluation/results/
"""
import os
import json
import csv
import statistics

RESULTS_JSON = "evaluation_results.json"
OUTPUT_DIR = "evaluation/results/"

os.makedirs(OUTPUT_DIR, exist_ok=True)

def flatten_scenarios(data):
    # Find all scenarios in the nested structure
    scenarios = []
    if isinstance(data, dict):
        for k, v in data.items():
            if k == "scenarios" and isinstance(v, list):
                scenarios.extend(v)
            elif isinstance(v, dict) or isinstance(v, list):
                scenarios.extend(flatten_scenarios(v))
    elif isinstance(data, list):
        for item in data:
            scenarios.extend(flatten_scenarios(item))
    return scenarios

def export_scenario_to_csv(scenario):
    name = scenario.get("scenario_name", "unknown")
    times = scenario.get("individual_times", [])
    if not times:
        return
    csv_path = os.path.join(OUTPUT_DIR, f"{name}.csv")
    stats = {
        "avg": statistics.mean(times),
        "min": min(times),
        "max": max(times),
        "std_dev": statistics.stdev(times) if len(times) > 1 else 0.0,
        "memory": scenario.get("memory_usage", ""),
        "num_queries": scenario.get("num_queries", "")
    }
    with open(csv_path, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["query_index", "time_ms"])
        for idx, t in enumerate(times):
            writer.writerow([idx, t])
        writer.writerow([])
        writer.writerow(["avg", stats["avg"]])
        writer.writerow(["min", stats["min"]])
        writer.writerow(["max", stats["max"]])
        writer.writerow(["std_dev", stats["std_dev"]])
        writer.writerow(["memory", stats["memory"]])
        writer.writerow(["num_queries", stats["num_queries"]])

def main():
    with open(RESULTS_JSON, "r") as f:
        data = json.load(f)
    scenarios = flatten_scenarios(data)
    for scenario in scenarios:
        export_scenario_to_csv(scenario)
    print(f"Exported {len(scenarios)} scenario CSVs to {OUTPUT_DIR}")

if __name__ == "__main__":
    main()
