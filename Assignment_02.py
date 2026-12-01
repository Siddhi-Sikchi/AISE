from collections import deque

# Function to create graph
def create_graph(vertices, edges):

    graph = {i: [] for i in range(vertices)}

    print("Enter edges (source destination):")

    for i in range(edges):

        while True:
            try:
                u, v = map(int, input().split())

                if u < 0 or u >= vertices or v < 0 or v >= vertices:
                    print("Invalid vertices! Enter values between 0 and", vertices - 1)
                    continue

                graph[u].append(v)
                graph[v].append(u)  # Undirected graph
                break

            except ValueError:
                print("Invalid input! Enter two integers.")

    return graph


# Function for BFS
def bfs(graph, start):

    visited = set()
    queue = deque([start])
    visited.add(start)

    traversal = []

    while queue:

        node = queue.popleft()
        traversal.append(node)

        for neighbor in graph[node]:

            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)

    return traversal


# Recursive DFS helper function
def dfs_helper(graph, node, visited, traversal):

    visited.add(node)
    traversal.append(node)

    for neighbor in graph[node]:

        if neighbor not in visited:
            dfs_helper(graph, neighbor, visited, traversal)


# Function for DFS
def dfs(graph, start):

    visited = set()
    traversal = []

    dfs_helper(graph, start, visited, traversal)

    return traversal


# Main function
def main():

    try:
        vertices = int(input("Enter number of vertices: "))

        if vertices <= 0:
            print("Number of vertices must be positive!")
            return

        if vertices > 10000:
            print("Too many vertices!")
            return

        edges = int(input("Enter number of edges: "))

        max_edges = vertices * (vertices - 1) // 2

        if edges < 0 or edges > max_edges:
            print("Invalid number of edges!")
            return

        graph = create_graph(vertices, edges)

        start = int(input("Enter starting vertex: "))

        if start < 0 or start >= vertices:
            print("Invalid starting vertex!")
            return

        print("\nBFS Traversal:", *bfs(graph, start))
        print("DFS Traversal:", *dfs(graph, start))

    except ValueError:
        print("Invalid input! Please enter integers.")


if __name__ == "__main__":
    main()
