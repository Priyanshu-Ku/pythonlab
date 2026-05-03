import random

# Function to display the room
def display(room):
    for row in room:
        print(row)
    print()

# Function to check if all rooms are clean
def is_all_clean(room):
    for row in room:
        if 1 in row:  # If there is still dirt (1) in any room
            return False
    return True

# Function to move the vacuum cleaner
def move_vacuum(x, y, n):
    moves = ['Up', 'Down', 'Left', 'Right']
    move = random.choice(moves)

    if move == 'Up' and x > 0:
        x -= 1
    elif move == 'Down' and x < n-1:
        x += 1
    elif move == 'Left' and y > 0:
        y -= 1
    elif move == 'Right' and y < n-1:
        y += 1

    return x, y

def calculate_performance(dirty_rooms, total_rooms):
    return 100 - ((dirty_rooms / total_rooms) * 100)

n = int(input("Enter the size of the room (n x n): "))
# Initialize room (0: clean, 1: dirty)
room = [[random.choice([0, 1]) for _ in range(n)] for _ in range(n)]

# Display initial room state
print("Initial room state:")
display(room)

# Vacuum cleaner starts at random location
x, y = random.randint(0, n-1), random.randint(0, n-1)
print(f"Vacuum cleaner starts at position ({x}, {y})\n")

# Simulation loop
rounds = 0
total_rooms = n * n

while not is_all_clean(room):
    rounds+=1
    dirty_rooms=0

    if room[x][y] == 1:
        print(f"Cleaning room at position ({x}, {y})")
        room[x][y] = 0  # Clean the room
    else:
        print(f"Room at position ({x}, {y}) is already clean")

    # Count remaining dirty rooms
    for row in room:
        dirty_rooms += row.count(1)

    # Calculate performance
    performance = calculate_performance(dirty_rooms, total_rooms)
    print(f"Performance after round {rounds}: {performance:.2f}%")
            
    # Move the vacuum cleaner to a new location
    x, y = move_vacuum(x, y, n)

    print(f"Room state after round {rounds}:") 
    display(room) 

# End of simulation
print(f"Simulation complete! Total rounds: {rounds}")
print("Final room state:")
display(room)