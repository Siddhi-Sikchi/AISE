
# Function to get valid room status
def get_room_status(room):
    while True:
        status = input(f"Enter status of Room {room} (Clean/Dirty): ").strip().lower()

        if status in ["clean", "dirty"]:
            return status

        print("Invalid input! Please enter Clean or Dirty.")


# Function to get valid vacuum cleaner position
def get_position():
    while True:
        position = input("Enter vacuum cleaner position (A/B): ").strip().upper()

        if position in ["A", "B"]:
            return position

        print("Invalid position! Please enter A or B.")


# Simple Reflex Agent
def vacuum_agent(roomA, roomB, position):

    rooms = {"A": roomA, "B": roomB}

    print("\n--- Vacuum Cleaner Agent ---")

    while True:

        # Check current room
        if rooms[position] == "dirty":
            print(f"Room {position} is Dirty")
            print("Action: SUCK")
            rooms[position] = "clean"

        # Check other room
        else:
            other = "B" if position == "A" else "A"

            if rooms[other] == "dirty":
                print(f"Room {position} is Clean")
                print(f"Action: MOVE TO {other}")
                position = other
            else:
                print("Both rooms are clean.")
                print("Action: NO ACTION")
                break

    return rooms


# Function to display final status
def display_status(rooms):

    print("\n--- Final Room Status ---")
    print("Room A:", rooms["A"].capitalize())
    print("Room B:", rooms["B"].capitalize())


# Main function
def main():

    roomA = get_room_status("A")
    roomB = get_room_status("B")
    position = get_position()

    final_rooms = vacuum_agent(roomA, roomB, position)

    display_status(final_rooms)


if __name__ == "__main__":
    main()
