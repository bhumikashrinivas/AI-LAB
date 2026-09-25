room = {
    "A": "Clean",
    "B": "Clean"
}

# Taking user input for dirty rooms
dirty_rooms = input("Enter dirty rooms (A/B or A,B): ").upper()

# Mark entered rooms as dirty
for r in dirty_rooms.split(","):
    r = r.strip()
    if r in room:
        room[r] = "Dirty"

position = input("Enter vacuum position (A/B): ").upper()

while "Dirty" in room.values():

    if room[position] == "Dirty":
        print("Room", position, "is dirty")
        print("Vacuum is cleaning...")
        room[position] = "Clean"

    else:
        print("Room", position, "is already clean")

    # Move to the other room
    if position == "A":
        position = "B"
    else:
        position = "A"

print("Both rooms are clean!")
