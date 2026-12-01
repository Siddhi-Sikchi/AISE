
import random

N = 8

# Function to calculate number of attacking queen pairs
def calculate_heuristic(board):

    conflicts = 0

    for i in range(N):
        for j in range(i + 1, N):

            # Check diagonal attacks
            if abs(board[i] - board[j]) == abs(i - j):
                conflicts += 1

    return conflicts


# Function to generate a random board
def generate_board():

    return [random.randint(0, N - 1) for _ in range(N)]


# Function to find the best neighboring board
def get_best_neighbor(board):

    best_board = board[:]
    best_value = calculate_heuristic(board)

    for col in range(N):

        for row in range(N):

            if row == board[col]:
                continue

            new_board = board[:]
            new_board[col] = row

            value = calculate_heuristic(new_board)

            if value < best_value:
                best_value = value
                best_board = new_board

    return best_board, best_value


# Hill Climbing algorithm
def hill_climbing(max_restarts):

    for attempt in range(max_restarts):

        board = generate_board()
        current_value = calculate_heuristic(board)

        while True:

            if current_value == 0:
                return board, attempt + 1

            neighbor, neighbor_value = get_best_neighbor(board)

            # Stop if no better neighbor exists
            if neighbor_value >= current_value:
                break

            board = neighbor
            current_value = neighbor_value

    return None, max_restarts


# Function to display chessboard
def display_board(board):

    print("\nSolution Board:\n")

    for row in range(N):

        for col in range(N):

            if board[col] == row:
                print("Q", end=" ")
            else:
                print(".", end=" ")

        print()


# Main function
def main():

    try:
        restarts = int(input("Enter maximum number of restarts: "))

        if restarts <= 0 or restarts > 100000:
            print("Enter a positive number of restarts (maximum 100000).")
            return

        solution, attempts = hill_climbing(restarts)

        if solution is not None:

            print("\nSolution Found!")
            print("Number of attempts:", attempts)
            print("Number of attacking pairs:",
                  calculate_heuristic(solution))

            display_board(solution)

        else:
            print("\nSolution not found.")
            print("Maximum restarts reached:", attempts)
            print("Try increasing the number of restarts.")

    except ValueError:
        print("Invalid input! Enter an integer.")


if __name__ == "__main__":
    main()
