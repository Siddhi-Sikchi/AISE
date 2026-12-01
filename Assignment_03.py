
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
                    print("Negative cost is not allowed! Try again.")
                    continue

                graph[u].append((v, cost))
                graph[v].append((u, cost))  # Undirected graph
                break

            except ValueError:
                print("Invalid input! Enter three integers.")

    return graph


# Function to perform Uniform Cost Search
def uniform_cost_search(graph, start, goal):

    # Priority queue: (cost, current_node, path)
    pq = [(0, start, [start])]

    visited = set()

    while pq:

        cost, node, path = heapq.heappop(pq)

        # Skip already visited nodes
        if node in visited:
            continue

        visited.add(node)

        # Goal reached
        if node == goal:
            return path, cost

        # Explore neighboring nodes
        for neighbor, edge_cost in graph[node]:

            if neighbor not in visited:
                new_cost = cost + edge_cost

                heapq.heappush(
                    pq,
                    (new_cost, neighbor, path + [neighbor])
                )

    return None, None


# Function to display result
def display_result(path, cost):

    if path is None:
        print("\nNo path exists between source and destination.")
    else:
        print("\nLeast Cost Path:", " -> ".join(map(str, path)))
        print("Minimum Cost:", cost)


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

        start = int(input("Enter source vertex: "))
        goal = int(input("Enter destination vertex: "))

        if not (0 <= start < vertices and 0 <= goal < vertices):
            print("Invalid source or destination!")
            return

        path, cost = uniform_cost_search(graph, start, goal)

        display_result(path, cost)

    except ValueError:
        print("Invalid input! Please enter integers.")


if __name__ == "__main__":
    main()
