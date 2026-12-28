# MCON 141 — Class 12 — FC — Nested Lists Homework
# Name: Chana Roth
# Suggested time: 75 minutes. Work in order. For each exercise, read the instructions, plan your approach, write your code, run it and compare the output with the expected result. Correct any errors before moving on. Use only concepts covered in class. Replace each pass with your own code.

# %%
# 1. Secret message — indexing (15 minutes)
# The letter grid below contains hidden words. Before running code, write the row and column
# indices of C, A and T in a comment. Then print CAT, GOT and DARE by retrieving individual
# letters and concatenating them. Finally print the entire second row and the number of rows
# and columns.

letters = [["C", "A", "T"],
           ["B", "O", "R"],
           ["D", "G", "E"]]
# Write your code below.
#indices: C: [0][0], A: [0][1], T: [0][2]
print(letters[0][0] + letters[0][1] + letters[0][2])
print(letters[2][1] + letters[1][1] + letters[0][2])
print(letters[2][0] + letters[0][1] + letters[1][2] + letters[2][2])
print(letters[1])
print("Rows:", len(letters))
print("Columns:", len(letters[0]))
# %%
# 2. Repair the garden — updating and displaying (15 minutes)
# R means rose, D means daisy and T means tulip. Change the center flower to R and the
# bottom-right flower to D. Print the updated list. Then use nested loops to display each
# row on its own line, with spaces between flowers. Expected grid after changes: R D R / D R
# D / R D D (each slash represents a new line).

garden = [["R", "D", "R"],
          ["D", "T", "D"],
          ["R", "D", "T"]]
# Write your code below.
garden[1][1] = "R"
garden[2][2] = "D"
print(garden)

for row in garden:
    for flower in row:
        print(flower, end=" ")
    print()
# %%
# 3. Classroom temperatures — traversal and counting (20 minutes)
# Each row represents one day and each column represents one reading. Write a function
# count_warm(readings) that returns the number of readings at least 75. Use nested loops and
# a counter. Call your function with the supplied grid and print the result (expected: 4).
# Then call it with [[70, 71], [72, 73]] (expected: 0) and [[75]] (expected: 1).

temperatures = [[70, 75, 78],
                [72, 74, 80],
                [69, 75, 71]]

def count_warm(readings):
    # Replace pass with your code.
    count = 0
    for row in readings:
        for num in row:
            if num >= 75:
                count += 1
    return count


# Write your function calls below.

print(count_warm(temperatures))
print(count_warm([[70, 71],[72, 73]]))
print(count_warm([[75]]))


# %%
# 4. Theater seating — creating and searching (25 minutes)
# Create a 3-row, 4-column seating grid using a nested list literal. Every seat begins as O
# (open). Change row 0 column 1 and row 2 column 3 to X (occupied). Write count_open(seats)
# to return the number of open seats using nested loops. Write has_open_seat(seats) to
# return True if at least one seat is open, otherwise False. Print the grid and both
# results. Expected: 10 and True. Also test both functions with [["X", "X"]] (expected: 0
# and False).

# Create and update your seating grid here.
seating = [
        ["O","O","O","O"],
        ["O","O","O","O"],
        ["O","O","O","O"]
    ]

seating[0][1] = "X"
seating[2][3] = "X"

def count_open(seats):
    count = 0
    for row in seats:
        for seat in row:
            if seat == "O":
                count += 1
    return count


def has_open_seat(seats):
    for row in seats:
        for seat in row:
            if seat ==  "O":
                return True
    return False

# Write your function calls below.

print(seating)
print(count_open(seating))
print(has_open_seat(seating))

print(count_open([["X", "X"]]))
print(has_open_seat([["X","X"]]))


