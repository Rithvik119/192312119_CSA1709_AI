# Two-room vacuum cleaner problem
# 0 = dirty, 1 = clean
rooms = {"A": 0, "B": 0}
position = "A"

while 0 in rooms.values():
    print("Vacuum is in room", position)

    if rooms[position] == 0:
        print("Cleaning room", position)
        rooms[position] = 1

    # Move to the other room if any room remains dirty
    if 0 in rooms.values():
        position = "B" if position == "A" else "A"

print("Both rooms are clean.")
print("Final room status:", rooms)
