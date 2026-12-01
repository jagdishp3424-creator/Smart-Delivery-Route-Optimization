import time


def benchmark(graph, start, end):

    start_time = time.perf_counter()

    path, distance = graph.shortest_path(start, end)

    end_time = time.perf_counter()

    execution_time = (end_time - start_time) * 1000

    print("\n--- PERFORMANCE ANALYSIS ---")

    if path:
        print("Route:", " -> ".join(path))
        print("Distance:", distance, "km")
    else:
        print("No route found.")

    print(f"Execution Time: {execution_time:.6f} ms")

    print("\nComplexity:")
    print("Dijkstra with Min Heap:")
    print("Time: O((V + E) log V)")
    print("Space: O(V + E)")