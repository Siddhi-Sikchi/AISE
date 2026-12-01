
import heapq

# Function to create weighted graph
def create_graph(vertices, edges):

    graph = {i: [] for i in range(vertices)}

    print("Enter edges (source destination cost):")

    for i in range(edges):

        while True:
            try:
                u, v, cost = map(int, input().split())

                if u < 0 or u >= vertices or v < 0 or v >= vertices:
                    print("Invalid vertices! Try again.")
                    continue

                if cost < 0:
                    print("Negative edge cost is not allowed!")
                    continue

                graph[u].append((v, cost))
                graph[v].append((u, cost))

                break

            except ValueError:
                print("Invalid input! Enter three integers.")


    return graph


# Function to reconstruct path
def get_path(parent, start, goal):

    path = []
    current = goal

    while current is not None:
        path.append(current)

        if current == start:
            break

        current = parent[current]

    if path[-1] != start:
        return None

    return path[::-1]


# Greedy Best-First Search
def greedy_best_first_search(graph, heuristic, start, goal):

    priority_queue = [(heuristic[start], start)]

    visited = set()
    parent = {start: None}

    while priority_queue:

        h, node = heapq.heappop(priority_queue)

        if node in visited:
            continue

        visited.add(node)

        if node == goal:
            path = get_path(parent, start, goal)
            return path, calculate_cost(graph, path)

        for neighbor, cost in graph[node]:

            if neighbor not in visited and neighbor not in parent:
                parent[neighbor] = node

                heapq.heappush(
                    priority_queue,
                    (heuristic[neighbor], neighbor)
                )

    return None, None


# Function to calculate path cost
def calculate_cost(graph, path):

    total_cost = 0

    for i in range(len(path) - 1):

        for neighbor, cost in graph[path[i]]:

            if neighbor == path[i + 1]:
                total_cost += cost
                break

    return total_cost


# A* Search Algorithm
def a_star_search(graph, heuristic, start, goal):

    # Priority queue: (f value, g value, node)
    priority_queue = [(heuristic[start], 0, start)]

    g_cost = {start: 0}
    parent = {start: None}

    while priority_queue:

        f, current_cost, node = heapq.heappop(priority_queue)

        # Ignore outdated entries
        if current_cost != g_cost.get(node):
            continue

        if node == goal:
            path = get_path(parent, start, goal)
            return path, current_cost

        for neighbor, edge_cost in graph[node]:

            new_cost = current_cost + edge_cost

            if new_cost < g_cost.get(neighbor, float('inf')):

                g_cost[neighbor] = new_cost
                parent[neighbor] = node

                f_cost = new_cost + heuristic[neighbor]

                heapq.heappush(
                    priority_queue,
                    (f_cost, new_cost, neighbor)
                )

    return None, None


# Function to display result
def display_result(name, path, cost):

    print("\n" + name + ":")

    if path is None:
        print("No path exists.")
    else:
        print("Path:", " -> ".join(map(str, path)))
        print("Total Cost:", cost)


# Main function
def main():

    try:
        vertices = int(input("Enter number of vertices: "))

        if vertices <= 0 or vertices > 10000:
            print("Invalid number of vertices!")
            return

        edges = int(input("Enter number of edges: "))

        max_edges = vertices * (vertices - 1) // 2

        if edges < 0 or edges > max_edges:
            print("Invalid number of edges!")
            return

        graph = create_graph(vertices, edges)

        heuristic = []

        print("\nEnter heuristic values:")

        for i in range(vertices):

            while True:
                try:
                    h = int(input(f"h({i}): "))

                    if h < 0:
                        print("Heuristic cannot be negative!")
                        continue

                    heuristic.append(h)
                    break

                except ValueError:
                    print("Enter a valid integer.")

        start = int(input("\nEnter source vertex: "))
        goal = int(input("Enter destination vertex: "))

        if not (0 <= start < vertices and 0 <= goal < vertices):
            print("Invalid source or destination!")
            return

        # Run Greedy Best-First Search
        greedy_path, greedy_cost = greedy_best_first_search(
            graph, heuristic, start, goal
        )

        display_result(
            "Greedy Best-First Search",
            greedy_path,
            greedy_cost
        )

        # Run A* Search
        astar_path, astar_cost = a_star_search(
            graph, heuristic, start, goal
        )

        display_result("A* Search", astar_path, astar_cost)

    except ValueError:
        print("Invalid input! Please enter integers.")


if __name__ == "__main__":
    main()
