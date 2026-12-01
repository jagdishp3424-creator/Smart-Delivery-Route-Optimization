import heapq


class DeliveryGraph:
    def __init__(self):
        self.graph = {}

    def add_location(self, location):
        if location not in self.graph:
            self.graph[location] = []
            return True
        return False

    def add_road(self, source, destination, distance):
        if source not in self.graph:
            self.add_location(source)

        if destination not in self.graph:
            self.add_location(destination)

        self.graph[source].append((destination, distance))
        self.graph[destination].append((source, distance))

    def display_graph(self):
        print("\n--- DELIVERY NETWORK ---")

        if not self.graph:
            print("No locations available.")
            return

        for location, roads in self.graph.items():
            print(f"{location}: ", end="")

            if roads:
                print(", ".join(
                    f"{destination} ({distance} km)"
                    for destination, distance in roads
                ))
            else:
                print("No roads")

    def shortest_path(self, start, end):
        if start not in self.graph or end not in self.graph:
            return None, float("inf")

        distances = {location: float("inf") for location in self.graph}
        previous = {location: None for location in self.graph}

        distances[start] = 0

        priority_queue = [(0, start)]

        while priority_queue:
            current_distance, current = heapq.heappop(priority_queue)

            if current_distance > distances[current]:
                continue

            if current == end:
                break

            for neighbor, weight in self.graph[current]:
                new_distance = current_distance + weight

                if new_distance < distances[neighbor]:
                    distances[neighbor] = new_distance
                    previous[neighbor] = current
                    heapq.heappush(
                        priority_queue,
                        (new_distance, neighbor)
                    )

        if distances[end] == float("inf"):
            return None, float("inf")

        path = []
        current = end

        while current is not None:
            path.append(current)
            current = previous[current]

        path.reverse()

        return path, distances[end]