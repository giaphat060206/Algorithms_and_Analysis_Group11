"""
Test scenarios for comprehensive evaluation
"""

from typing import List, Dict, Any, Optional
import random

class TestScenarios:
    """
    Defines comprehensive test scenarios for evaluation.

    Includes:
    - Query sets for different graph sizes (100, 1000, 5000, 10000 nodes)
    - Constraint combinations (node avoidance, edge avoidance, both)
    - Hour variations (rush hour vs. off-peak)
    - Path length variations (short vs. long paths)
    """

    @staticmethod
    def get_query_sets_for_graph_size(graph_size: int) -> List[Dict[str, Any]]:
        """
        Get query sets for a specific graph size.

        Args:
            graph_size: Number of nodes in the graph

        Returns:
            List of query configurations for the graph size
        """
        base_queries = {
            100: 50,
            1000: 100,
            5000: 200,
            10000: 300
        }

        num_queries = base_queries.get(graph_size, 100)

        query_sets = []

        # Simple queries (no constraints)
        query_sets.append({
            'name': f'simple_{graph_size}',
            'graph_size': graph_size,
            'query_type': 'simple',
            'num_queries': num_queries,
            'constraints': None,
            'hour_range': None,
            'description': f'Simple queries on {graph_size} node graph'
        })

        # Node avoidance queries (varying avoidance set sizes)
        for avoid_count in [1, 3, 5, 10]:
            if avoid_count < graph_size // 10:  # Don't avoid too many nodes
                query_sets.append({
                    'name': f'avoid_nodes_{avoid_count}_{graph_size}',
                    'graph_size': graph_size,
                    'query_type': 'avoid_nodes',
                    'num_queries': num_queries // 2,
                    'constraints': {'avoid_nodes': avoid_count},
                    'hour_range': None,
                    'description': f'Queries avoiding {avoid_count} nodes on {graph_size} node graph'
                })

        # Edge avoidance queries
        for avoid_count in [1, 3, 5]:
            query_sets.append({
                'name': f'avoid_edges_{avoid_count}_{graph_size}',
                'graph_size': graph_size,
                'query_type': 'avoid_edges',
                'num_queries': num_queries // 2,
                'constraints': {'avoid_edges': avoid_count},
                'hour_range': None,
                'description': f'Queries avoiding {avoid_count} edges on {graph_size} node graph'
            })

        # Combined constraints (both nodes and edges)
        query_sets.append({
            'name': f'combined_constraints_{graph_size}',
            'graph_size': graph_size,
            'query_type': 'combined_constraints',
            'num_queries': num_queries // 2,
            'constraints': {'avoid_nodes': 2, 'avoid_edges': 2},
            'hour_range': None,
            'description': f'Queries with combined constraints on {graph_size} node graph'
        })

        return query_sets

    @staticmethod
    def get_constraint_combinations() -> List[Dict[str, Any]]:
        """
        Get all constraint combinations to test.

        Returns:
            List of constraint configurations
        """
        constraints = []

        # Single node avoidance
        constraints.append({
            'name': 'single_node_avoidance',
            'avoid_nodes': 1,
            'avoid_edges': 0,
            'description': 'Avoid single specific node'
        })

        # Multiple node avoidance (small set)
        constraints.append({
            'name': 'small_node_set_avoidance',
            'avoid_nodes': 3,
            'avoid_edges': 0,
            'description': 'Avoid small set of nodes (3 nodes)'
        })

        # Multiple node avoidance (medium set)
        constraints.append({
            'name': 'medium_node_set_avoidance',
            'avoid_nodes': 5,
            'avoid_edges': 0,
            'description': 'Avoid medium set of nodes (5 nodes)'
        })

        # Multiple node avoidance (large set)
        constraints.append({
            'name': 'large_node_set_avoidance',
            'avoid_nodes': 10,
            'avoid_edges': 0,
            'description': 'Avoid large set of nodes (10 nodes)'
        })

        # Single edge avoidance
        constraints.append({
            'name': 'single_edge_avoidance',
            'avoid_nodes': 0,
            'avoid_edges': 1,
            'description': 'Avoid single specific edge'
        })

        # Multiple edge avoidance
        constraints.append({
            'name': 'multiple_edge_avoidance',
            'avoid_nodes': 0,
            'avoid_edges': 3,
            'description': 'Avoid multiple edges (3 edges)'
        })

        # Combined avoidance (nodes + edges)
        constraints.append({
            'name': 'combined_node_edge_avoidance',
            'avoid_nodes': 2,
            'avoid_edges': 2,
            'description': 'Avoid both nodes and edges'
        })

        # Heavy constraints
        constraints.append({
            'name': 'heavy_constraints',
            'avoid_nodes': 5,
            'avoid_edges': 5,
            'description': 'Heavy constraints (5 nodes + 5 edges)'
        })

        return constraints

    @staticmethod
    def get_hour_variations() -> List[Dict[str, Any]]:
        """
        Get hour variations for testing (rush hour vs. off-peak).

        Returns:
            List of hour configurations
        """
        hours = []

        # Rush hour periods (morning and evening peak)
        rush_hours = [7, 8, 17, 18]
        for hour in rush_hours:
            hours.append({
                'name': f'rush_hour_{hour}',
                'hour': hour,
                'period': 'rush_hour',
                'description': f' Rush hour at {hour}:00',
                'expected_congestion': 'high'
            })

        # Off-peak hours (night and early morning)
        off_peak_hours = [2, 3, 4, 5, 6, 12, 13, 14, 15, 16, 22, 23]
        for hour in off_peak_hours:
            hours.append({
                'name': f'off_peak_{hour}',
                'hour': hour,
                'period': 'off_peak',
                'description': f'Off-peak hour at {hour}:00',
                'expected_congestion': 'low'
            })

        # Midday hours
        midday_hours = [10, 11, 19, 20, 21]
        for hour in midday_hours:
            hours.append({
                'name': f'midday_{hour}',
                'hour': hour,
                'period': 'midday',
                'description': f'Midday hour at {hour}:00',
                'expected_congestion': 'medium'
            })

        return hours

    @staticmethod
    def get_path_length_variations() -> List[Dict[str, Any]]:
        """
        Get path length variations (short vs. long paths).

        Returns:
            List of path length configurations
        """
        path_lengths = []

        # Short paths (close nodes)
        path_lengths.append({
            'name': 'short_paths',
            'distance_range': (1, 5),
            'description': 'Short paths (1-5 hops)',
            'expected_complexity': 'low'
        })

        # Medium paths
        path_lengths.append({
            'name': 'medium_paths',
            'distance_range': (6, 15),
            'description': 'Medium paths (6-15 hops)',
            'expected_complexity': 'medium'
        })

        # Long paths
        path_lengths.append({
            'name': 'long_paths',
            'distance_range': (16, 50),
            'description': 'Long paths (16-50 hops)',
            'expected_complexity': 'high'
        })

        # Very long paths (for large graphs)
        path_lengths.append({
            'name': 'very_long_paths',
            'distance_range': (51, 200),
            'description': 'Very long paths (51-200 hops)',
            'expected_complexity': 'very_high'
        })

        return path_lengths

    @staticmethod
    def generate_comprehensive_test_scenarios() -> List[Dict[str, Any]]:
        """
        Generate comprehensive test scenarios combining all variations.

        Returns:
            List of comprehensive test scenarios
        """
        scenarios = []

        # Graph sizes to test
        graph_sizes = [100, 1000, 5000, 10000]

        for graph_size in graph_sizes:
            # Get query sets for this graph size
            query_sets = TestScenarios.get_query_sets_for_graph_size(graph_size)

            # Get hour variations
            hour_variations = TestScenarios.get_hour_variations()

            # Get path length variations
            path_variations = TestScenarios.get_path_length_variations()

            # Combine everything
            for query_set in query_sets:
                for hour_var in hour_variations:
                    for path_var in path_variations:
                        # Create scenario name
                        scenario_name = f"{query_set['name']}_{hour_var['name']}_{path_var['name']}"

                        # Create scenario
                        scenario = {
                            'name': scenario_name,
                            'graph_size': graph_size,
                            'num_queries': max(10, query_set['num_queries'] // 10),  # Reduce for combinations
                            'query_type': query_set['query_type'],
                            'constraints': query_set['constraints'],
                            'hour': hour_var['hour'],
                            'hour_period': hour_var['period'],
                            'path_length_range': path_var['distance_range'],
                            'description': f"{query_set['description']} at {hour_var['description']} with {path_var['description']}",
                            'expected_congestion': hour_var['expected_congestion'],
                            'expected_complexity': path_var['expected_complexity']
                        }

                        scenarios.append(scenario)

        return scenarios

    @staticmethod
    def get_scalability_test_scenarios() -> List[Dict[str, Any]]:
        """
        Get scenarios specifically for scalability testing.

        Returns:
            List of scalability test scenarios
        """
        scenarios = []

        # Focus on graph size scaling with consistent other parameters
        graph_sizes = [100, 1000, 5000, 10000]

        for graph_size in graph_sizes:
            # Simple queries for scalability baseline
            scenarios.append({
                'name': f'scalability_simple_{graph_size}',
                'graph_size': graph_size,
                'num_queries': 50,
                'query_type': 'simple',
                'constraints': None,
                'hour': 9,  # Mid-morning
                'path_length_range': (5, 20),
                'description': f'Scalability test: simple queries on {graph_size} nodes'
            })

            # Constrained queries for scalability with constraints
            scenarios.append({
                'name': f'scalability_constrained_{graph_size}',
                'graph_size': graph_size,
                'num_queries': 30,
                'query_type': 'combined_constraints',
                'constraints': {'avoid_nodes': 2, 'avoid_edges': 2},
                'hour': 8,  # Rush hour
                'path_length_range': (5, 20),
                'description': f'Scalability test: constrained queries on {graph_size} nodes'
            })

        return scenarios

    @staticmethod
    def get_complexity_analysis_scenarios() -> List[Dict[str, Any]]:
        """
        Get scenarios for complexity analysis (varying graph sizes).

        Returns:
            List of complexity analysis scenarios
        """
        return TestScenarios.get_scalability_test_scenarios()

    @staticmethod
    def print_scenario_summary(scenarios: List[Dict[str, Any]] = None):
        """
        Print a summary of test scenarios.

        Args:
            scenarios: List of scenarios to summarize (uses all if None)
        """
        if scenarios is None:
            scenarios = TestScenarios.generate_comprehensive_test_scenarios()

        print("Test Scenarios Summary:")
        print("=" * 60)

        # Group by graph size
        size_groups = {}
        for scenario in scenarios:
            size = scenario['graph_size']
            if size not in size_groups:
                size_groups[size] = []
            size_groups[size].append(scenario)

        for size in sorted(size_groups.keys()):
            group_scenarios = size_groups[size]
            print(f"\nGraph Size: {size} nodes ({len(group_scenarios)} scenarios)")

            # Count by query type
            type_counts = {}
            for scenario in group_scenarios:
                qtype = scenario['query_type']
                type_counts[qtype] = type_counts.get(qtype, 0) + 1

            for qtype, count in type_counts.items():
                print(f"  {qtype}: {count} scenarios")

        total_scenarios = len(scenarios)
        total_queries = sum(s['num_queries'] for s in scenarios)
        print(f"\nTotal: {total_scenarios} scenarios, {total_queries} queries")