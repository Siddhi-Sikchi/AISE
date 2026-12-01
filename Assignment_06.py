
def is_safe(graph, colors, node, color):
    for neighbor in graph[node]:
        if colors[neighbor] == color:
            return False
    return True


def solve_csp(graph, colors, nodes, index, color_list):
    if index == len(nodes):
        return True

    node = nodes[index]

    for color in color_list:
        if is_safe(graph, colors, node, color):
            colors[node] = color

            if solve_csp(graph, colors, nodes, index + 1, color_list):
                return True

            colors[node] = None

    return False


def display_result(colors):
    print("\nMap Coloring Solution:")
    for region, color in colors.items():
        print(region, ":", color)


def main():
    try:
        count = int(input("Enter number of regions: "))

        if count <= 0:
            print("Number of regions must be positive.")
            return

        regions = []
        print("Enter region names:")

        for i in range(count):
            region = input().strip()

            if not region or region in regions:
                print("Invalid or duplicate region name.")
                return

            regions.append(region)

        graph = {region: [] for region in regions}

        edge_count = int(input("Enter number of neighboring region pairs: "))

        if edge_count < 0:
            print("Number of pairs cannot be negative.")
            return

        print("Enter neighboring region pairs:")

        for i in range(edge_count):
            region1, region2 = input().split()

            if region1 not in graph or region2 not in graph:
                print("Invalid region name.")
                return

            if region1 == region2:
                print("A region cannot be its own neighbor.")
                return

            if region2 not in graph[region1]:
                graph[region1].append(region2)
                graph[region2].append(region1)

        color_count = int(input("Enter number of available colors: "))

        if color_count <= 0:
            print("Number of colors must be positive.")
            return

        color_list = []

        print("Enter color names:")
        for i in range(color_count):
            color = input().strip()

            if not color or color in color_list:
                print("Invalid or duplicate color.")
                return

            color_list.append(color)

        colors = {region: None for region in regions}

        if solve_csp(graph, colors, regions, 0, color_list):
            display_result(colors)
        else:
            print("No valid coloring solution exists.")

    except ValueError:
        print("Invalid input. Please enter valid values.")
    except EOFError:
        print("Input ended unexpectedly.")


if __name__ == "__main__":
    main()
