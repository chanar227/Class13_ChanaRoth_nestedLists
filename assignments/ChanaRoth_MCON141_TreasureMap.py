# MCON 141 Project - Treasure Map
# Chana Roth
#
# ==Psuedocode:==
#
# - Overview:
# Text-based treasure-hunting game in python
# Players explore 4x4 maps to find 3 treasures and have 8 attempts.
# - Program:
# While loop - break if win/use all 8 attempts.
# Two-dimentinal lists, row/col indices, nested loops, counteres, functions, return, bollean and decisions, input validate, exception handling, testing/debug.
#
# - List of Functions:
# 1) create_board = create empty list - 4 inner rows each with 4 "?"return exploration board
#
# 2) display_board(board) = input 4x4 player board. nested loops, print each row on new line
#
# 3) valid_location(baord, row, col) = input board, row, col - check if row/col between 0-3 and if board[row][col] = ?. return true if all pass.
#
# 4) explore_location(treasure_map, board, row, col) = input treasure_map, board, row, and col. - read "T","R","." from it. update boards[row][col] with same symbol, leave treasue_map the same. return symbols.
#
# 5) count_treasures(board) = input board. counter = 0. Use nested loops, add 1 to counter everytime sees "T" - return count
#
# 6) main() = prints welcome player/rules,create hidden 4x4 map with 3 "T", "R", ".", calls functions, sets attempts = 8... use loop, input and validation...print game over message(success and failing).


##

#stage 1
def create_board():
    board = []

    for r in range(4):
        row = []
        for c in range(4):
            row.append("?")
        board.append(row)
    return board


# test:
# b = create_board()
# print("Number Rows:", len(b))
# print("Number symbols in row 0:", len(b[0]))
# print("Initial board:", b)
# #change
# b[1][2] = "T"
# print("Change in row 1, col 2, board:", b)


#stage 2:
def display_board(board):
    for row in board:
        for mystery in row:
            print(mystery, end=" ")
        print()

#testing:
# two_b = create_board()
# print("New board:")
# display_board(two_b)
#
# two_b[0][0] = "T"
# two_b[2][1] = "R"
# two_b[3][2] = "."
# print("Board with changes:")
# display_board(two_b)


#stage 3:
def valid_location(board, row, col):
    if row < 0 or row > 3:
        return False
    elif col < 0 or col > 3:
        return False
    elif board[row][col] != "?":
        return False
    else:
        return True

#Testing:
# three_b = create_board()
# print("In range - Expect True:", valid_location(three_b, 0, 0))
# print("In range - Expect True:", valid_location(three_b, 3, 3))
# print("Out of range - Expect False:", valid_location(three_b, -1, 0))
# print("Out of range - Expect False:", valid_location(three_b, 0, -1))
# print("Out of range - Expect False:", valid_location(three_b, 4, 0))
# print("Out of range - Expect False:", valid_location(three_b, 0, 4))
#
# three_b[1][0] = "T"
# print("Explored already - Expect False:", valid_location(three_b,1,0))


#stage 4:
def explore_location(treasure_map, board, row, col):
    found = treasure_map[row][col]
    board[row][col] = found

    return found

#Testing:
# treasure_map = [
#     ["T", ".", ".", "R"],
#     [".", ".", "T", "."],
#     ["R", ".", ".", "."],
#     [".", "T", ".", "."]
# ]
# four_b = create_board()
# print(explore_location(treasure_map, four_b, 0, 0))
# display_board(four_b)
# print(explore_location(treasure_map, four_b, 0, 3))
# display_board(four_b)
# print(explore_location(treasure_map, four_b, 0, 2))
# display_board(four_b)


#stage 5:
def count_treasures(board):
    count = 0
    for row in board:
        for symbol in row:
            if symbol == "T":
                count += 1
    return count


#Testing:
# five_b = create_board()
# print(count_treasures(five_b))
# five_b[0][0] = "T"
# print(count_treasures(five_b))
# five_b[1][0] = "T"
# print(count_treasures(five_b))
# five_b[3][2] = "T"
# print(count_treasures(five_b))


#stage 6 - main()
def main():

    print("Welcome to The Treasure Python Game: please read instructions below:")
    print("\n====Game Rules====")
    print("\n - Your goal is to find all 3 hidden treasures on the 4x4 underwater treasure map within 8 tries. ")
    print(" - Enter row and column numbers when asked, each new spot explored uses 1 try and reveals T (treasure), R (rock), or . (empty space).")
    print(" - Invalid numbers/spots inserted will not cost you any attempts.")
    print("\n**Find all 3 treasure and you win the game - ENJOY!**")
    print("\n===================")

    treasure_map = [
        ["T", ".", ".", "R"],
        [".", ".", "T", "."],
        ["R", ".", ".", "."],
        [".", "T", ".", "."]
    ]

    explore_map = create_board()
    attempts = 8
    display_board(explore_map)

    while attempts > 0 and count_treasures(explore_map) < 3:
        try:
            row = int(input("\nEnter row number: "))
            col = int(input("Enter column number: "))

            if not valid_location(explore_map, row, col):
                raise ValueError("Either your row and col are not in the range of 0-3. or you already explored that location.")

        except ValueError as e:
            print(f"*Error: {e}")
            continue

        symbol = explore_location(treasure_map, explore_map, row, col)
        if symbol == "T":
            print("You found a treasure! (T)")
        elif symbol == "R":
            print("You uncovered a rock. (R)")
        else:
            print("Empty Space (.)")

        attempts -= 1
        display_board(explore_map)
        print("*Treasures discovered:",count_treasures(explore_map))
        print("*Attempts Remaining:", attempts)


    if count_treasures(explore_map) == 3:
        print("\nCongrats! you have found all 3 treasures!")
    else:
        print("\nGame over! No more attempts left.")

main()


#
# ========================
#         Part A:
# ========================
# *See above, in each helper function below it in comments are tests.
# Functions:
#
# 1. create_board:
# - Test: Call create_board() and modify b[1][2] = "T"
# - Expected: 4 rows, 4 elements per row, all "?", and changing [1][2] changes only that spot into a T.
# - Actual Output:
# [['?', '?', '?', '?'], ['?', '?', '?', '?'], ['?', '?', '?', '?'], ['?', '?', '?', '?']]
# Number Rows: 4
# Number symbols in row 0: 4
# Initial board: [['?', '?', '?', '?'], ['?', '?', '?', '?'], ['?', '?', '?', '?'], ['?', '?', '?', '?']]
# Change in row 1, col 2, board: [['?', '?', '?', '?'], ['?', '?', 'T', '?'], ['?', '?', '?', '?'], ['?', '?', '?', '?']]
# Result: Passed
#
# 2, display_board:
# - Test: REgular board (all mystery) then change [0][0] = "T", [2][1] = "R", [3][2] = "."
# - Expected: 4x4 grid with mystery marks, then updated with the three symbols in the positions they were assigned to.
# - Actual Output:
# New board:
# ? ? ? ?
# ? ? ? ?
# ? ? ? ?
# ? ? ? ?
# Board with changes:
# T ? ? ?
# ? ? ? ?
# ? R ? ?
# ? ? . ?
# Result: Passed
#
# 3. valid_location()
# - Test: Within range 0-3: (0,0), (3,3)
# - Expect True = pass
# - Test: Out of range 0-3: (-1,0), (0,-1), (4,0), (0,4)
# - Expect False = pass
# - Test already explored: (1,0)
# - Expect False, already explored = actual output
# - Entire Output:
# In range - Expect True: True
# In range - Expect True: True
# Out of range - Expect False: False
# Out of range - Expect False: False
# Out of range - Expect False: False
# Out of range - Expect False: False
# Explored already - Expect False: False
# - Result: Passed
#
# 4. explore_location:
# - Test: treasure_map and new board, for uncovering mystery marks - checked at (0,0), (0,3) , and (0,1).
# - Expected: Returns of T, R, . and updates in those spots on board.
# Actual Output:
# T
# T ? ? ?
# ? ? ? ?
# ? ? ? ?
# ? ? ? ?
# R
# T ? ? R
# ? ? ? ?
# ? ? ? ?
# ? ? ? ?
# .
# T . ? R
# ? ? ? ?
# ? ? ? ?
# ? ? ? ?
# Result: Passed
#
# 5. count_treasures:
# - Test: boards containing 0 then 1 then 2 then 3 "T" (treasures)
# - Expected: 0, 1, 2, 3
# - Actual output:
# 0
# 1
# 2
# 3
# Result: passed
#
#
#
# ========================
#         Part B:
# ========================
# 3 Bug Plan
#
# ==INVESTIGATION NUMBER 1==
#
# - Function: create_board
# - Problem: incorrect board updates/loop/list structure.
# * Predict:
# Test: call create_board() and modify b[1][2] = "T"
# Expected: 4 rows of "?" and the  b[1][2] = "T" cahnges row1,col2
# * Run:
# Output:
# Board after changing [1][2]: [['?', '?', 'T', '?', '?', '?', '?', '?', '?', '?', '?', '?', '?', '?', '?', '?'], ['?', '?', 'T', '?', '?', '?', '?', '?', '?', '?', '?', '?', '?', '?', '?', '?'], ['?', '?', 'T', '?', '?', '?', '?', '?', '?', '?', '?', '?', '?', '?', '?', '?'], ['?', '?', 'T', '?', '?', '?', '?', '?', '?', '?', '?', '?', '?', '?', '?', '?']]
# Whats Wrong? each row has 16 "?" not 4 and b[1][2] = "T" changed index 2 in every row.
# * Investigate:
# Code:
# def create_board():
#     board = []
#     row = []
#     for r in range(4):
#         for c in range(4):
#             row.append("?")
#         board.append(row)
#     return board
#
# #test
# b = create_board()
# b[1][2] = "T"
# print("Board after changing [1][2]:", b)
#
# diagnostic prints:
# print("DEBUG row", r, "length:", len(row), "id:", id(row))
# Observed variable values:
# DEBUG row 0 length: 4 id: 3038480158912
# DEBUG row 1 length: 8 id: 3038480158912
# DEBUG row 2 length: 12 id: 3038480158912
# DEBUG row 3 length: 16 id: 3038480158912
#
# Realization: len of row grew from 4 to 16, id stayed the same pointing them to one list.
#
# * Diagnose:
# Correct code:
#
# def create_board():
#     board = []
#     for r in range(4):
#         row = []
#         for c in range(4):
#             row.append("?")
#         board.append(row)
#     return board
# - Works: Placing row = [] inside outer loop creates new emoty list for each row.
#
# * Verify:
# [['?', '?', '?', '?'], ['?', '?', '?', '?'], ['?', '?', '?', '?'], ['?', '?', '?', '?']]
# Number Rows: 4
# Number symbols in row 0: 4
# Initial board: [['?', '?', '?', '?'], ['?', '?', '?', '?'], ['?', '?', '?', '?'], ['?', '?', '?', '?']]
# Change in row 1, col 2, board: [['?', '?', '?', '?'], ['?', '?', 'T', '?'], ['?', '?', '?', '?'], ['?', '?', '?', '?']]
#
# -Pass-
#
# * Regression Test:
# Test 1: Check number of rows with len(b)
# Expected result: 4
# Actual output:
# 4
# -Pass
# Test 2: Check number of columns in row 0 with len(b[0])
# Expected result: 4
# Actual output:
# 4
# -Pass-
#
# * Reflect:
# - List outside of loop and appending it multiple times stores in same list in memory.
# - Prevent: Think through design of loop, look at what your writing.
#
#
# ==INVESTIGATION NUMBER 2==
#
# - Function: explore_location
# - Type of problem: Incorrect function arguments
#
# * Predict:
# Test: Call explore_location(treasure_map, four_b, 0, 0) where four_b = create_board
# Expected: Uncovers treasure_map[0][0], updates four_b[0][0] to "T", and returns "T".
#
# * Run:
# Output:
# Traceback (most recent call last):
#   File "c:\users\chana\chanaroth_mcon141_treasuremap.py", line 108, in <module>
#     print(explore_location(treasure_map, four_b, 0, 0))
#           ~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^
#   File "c:\users\chana\chanaroth_mcon141_treasuremap.py", line 96, in explore_location
#     board[row][col] = found
#     ~~~~~^^^^^
# TypeError: 'function' object is not subscriptable
#
# Whats Wrong? Python crashed with a TypeError because ()
# were left off of create_board function, so no update to board was made.
#
# * Investigate:
# Code:
# def explore_location(treasure_map, board, row, col):
#     found = treasure_map[row][col]
#     board[row][col] = found
#
#     return found
#
# #Testing:
# treasure_map = [
#     ["T", ".", ".", "R"],
#     [".", ".", "T", "."],
#     ["R", ".", ".", "."],
#     [".", "T", ".", "."]
# ]
# four_b = create_board
# print(explore_location(treasure_map, four_b, 0, 0))
# display_board(four_b)
# print(explore_location(treasure_map, four_b, 0, 3))
# display_board(four_b)
# print(explore_location(treasure_map, four_b, 0, 2))
# display_board(four_b)
#
# diagnostic prints:
# print("DEBUG type of four_b:", type(four_b))
# Observed variable values:
# DEBUG type of four_b: <class 'function'>
#
# Realization: Because parentheses () were left off create_board, code did not run as wanted.
#
# * Diagnose:
# Why it occurred: Writing a function name without parentheses in Python references the function object rather than executing it and returning its value.
# Correct code:
# four_b = create_board()
# print(explore_location(treasure_map, four_b, 0, 0))
# - Works: Adding parentheses () executes create_board() and assigns the returned 4x4 list of "?" strings to four_b.
#
# * Verify:
# T
# T ? ? ?
# ? ? ? ?
# ? ? ? ?
# ? ? ? ?
#
# -Pass-
#
# * Regression Test:
# Test 1: Call explore_location(treasure_map, four_b, 0, 3)
# Expected result: Returns "R" and updates [0][3] to "R"
# Actual output:
# R
# T ? ? R
# ? ? ? ?
# ? ? ? ?
# ? ? ? ?
# -Pass-
# Test 2: Call explore_location(treasure_map, four_b, 0, 1)
# Expected result: Returns "." and updates [0][1] to "."
# Actual output:
# .
# T . ? R
# ? ? ? ?
# ? ? ? ?
# ? ? ? ?
# -Pass-
#
# * Reflect:
# - Functions in Python must be called with parentheses () to run and return a value; omitting () passes the function object itself.
# - Prevent: Careless mistake, rememeber to check over evrything carefully adn alwasy follow functions with (). Also if still forget, whenever see "'function' object is not subscriptable", check that () be included when calling the function.
#
#
# ==INVESTIGATION NUMBER 3==
#
# - Function: valid_location
# - Problem: Incorrect Boolean conditions (Deliberately introduced fault).
#
# * Predict:
# Test: Call valid_location(three_b, 3, 3) on a regular board.
# Expected: Returns True because (3, 3) is within 0-3 and is still "?".
#
# * Run:
# Output:
# Result for (3, 3): False
#
# Whats Wrong? Valid bottom-right corner coordinate (3, 3) was wrongly rejected as False.
#
# * Investigate:
# Code:
# def valid_location(board, row, col):
#
#     if row < 0 or row >= 3:
#         return False
#     elif col < 0 or col > 3:
#         return False
#     elif board[row][col] != "?":
#         return False
#     else:
#         return True
#
# diagnostic prints:
# print("DEBUG row:", row, "col:", col, "row >= 3:", row >= 3)
# Observed variable values:
# DEBUG row: 3 col: 3 row >= 3: True
#
# Realization: When row is 3, row >= 3 evaluates to True and it exits early with False.
#
# * Diagnose:
# Why it occurred: Using >= 3 instead of > 3 includes the 3, so it treats row index 3 as out of range even though valid indices on a 4x4 grid are 0, 1, 2, and 3.
# Correct code:
# def valid_location(board, row, col):
#     if row < 0 or row > 3:
#         return False
#     elif col < 0 or col > 3:
#         return False
#     elif board[row][col] != "?":
#         return False
#     else:
#         return True
# - Works: Changing >= 3 to > 3 allows row index 3 while still rejecting any row 4 or higher.
#
# * Verify:
# Result for (3, 3): True
#
# -Pass-
#
# * Regression Test:
# Test 1: Call valid_location(three_b, 0, 0)
# Expected result: True
# Actual output:
# True
# -Pass-
# Test 2: Call valid_location(three_b, 4, 0)
# Expected result: False
# Actual output:
# False
# -Pass-
#
# * Reflect:
# - Also, due to careless mistakes. Be careful with boolean logic, because even though small, cna mess up code.
# - Prevent: Test boundary edge cases like 0 and 3 on a 0-indexed 4x4 board to confirm valid corners are accepted.
#
#
# ========================
#         Part C:
# ========================
# Test the Game:
# How it Looks at Start:
# Welcome to The Treasure Python Game: please read instructions below:
#
# ====Game Rules====
#
#  - Your goal is to find all 3 hidden treasures on the 4x4 underwater treasure map within 8 tries.
#  - Enter row and column numbers when asked, each new spot explored uses 1 try and reveals T (treasure), R (rock), or . (empty space).
#  - Invalid numbers/spots inserted will not cost you any attempts.
#
# **Find all 3 treasure and you win the game - ENJOY!**
#
# ===================
# ? ? ? ?
# ? ? ? ?
# ? ? ? ?
# ? ? ? ?
#
# Enter row number:
#
# 1. Find a Treasure:
# Expect: T shown in [0][0], count tresure = 1, attempts left = 7
# Pass
# Output:
# Enter row number: 0
# Enter column number: 0
# You found a treasure! (T)
# T ? ? ?
# ? ? ? ?
# ? ? ? ?
# ? ? ? ?
# *Treasures discovered: 1
# *Attempts Remaining: 7
#
#
# 2. Find a Rock:
# Expect: R shown in [0][3], 1 treasure, 6 attmepts left
# Pass
# Output:
# Enter row number: 0
# Enter column number: 3
# You uncovered a rock. (R)
# T ? ? R
# ? ? ? ?
# ? ? ? ?
# ? ? ? ?
# *Treasures discovered: 1
# *Attempts Remaining: 6
#
# 3. Find Empty Space:
# Expect: . shown in [3][3]. 1 treasure, 5 attmempts.
# Pass
# Output:
# Enter row number: 3
# Enter column number: 3
# Empty Space (.)
# T ? ? R
# ? ? ? ?
# ? ? ? ?
# ? ? ? .
# *Treasures discovered: 1
# *Attempts Remaining: 5
#
# 4. Enter Negative Coordinate:
# Expect: Error message
# Pass
# Ouput:
# Enter row number: -1
# Enter column number: 2
# *Error: Either your row and col are not in the range of 0-3. or you already explored that location.
#
# 5. Enter a coordinate greater than 3:
# Expect: Error message
# Pass
# Ouput:
# Enter row number: 5
# Enter column number: 0
# *Error: Either your row and col are not in the range of 0-3. or you already explored that location.
#
# 6. Enter non-integer:
# Expect: Error message
# Pass
# Ouput:
# Enter row number: two
# *Error: invalid literal for int() with base 10: 'two'
#
# 7. Repeat Location:
# Expect: Error message
# Pass
# Ouput:
# Enter row number: 0
# Enter column number: 0
# *Error: Either your row and col are not in the range of 0-3. or you already explored that location.
#
# 8. Find all three treasures:
# Expect: Congrats! you have found all 3 treasures!
# Pass
# Output:
# Enter row number: 3
# Enter column number: 1
# You found a treasure! (T)
# T ? ? R
# ? ? ? ?
# ? ? ? ?
# ? T ? .
# *Treasures discovered: 2
# *Attempts Remaining: 4
#
# Enter row number: 1
# Enter column number: 2
# You found a treasure! (T)
# T ? ? R
# ? ? T ?
# ? ? ? ?
# ? T ? .
# *Treasures discovered: 3
# *Attempts Remaining: 3
#
# Congrats! you have found all 3 treasures!
#
# 9. use eight attempts, without finding all treasures:
# Expect: Game over! No more attempts left.
# Pass
# Output
# Enter row number: 0
# Enter column number: 1
# Empty Space (.)
# ? . ? ?
# ? ? ? ?
# ? ? ? ?
# ? ? ? ?
# *Treasures discovered: 0
# *Attempts Remaining: 7
#
# Enter row number: 2
# Enter column number: 0
# You uncovered a rock. (R)
# ? . ? ?
# ? ? ? ?
# R ? ? ?
# ? ? ? ?
# *Treasures discovered: 0
# *Attempts Remaining: 6
#
# Enter row number: 0
# Enter column number: 3
# You uncovered a rock. (R)
# ? . ? R
# ? ? ? ?
# R ? ? ?
# ? ? ? ?
# *Treasures discovered: 0
# *Attempts Remaining: 5
#
# Enter row number: 3
# Enter column number: 1
# You found a treasure! (T)
# ? . ? R
# ? ? ? ?
# R ? ? ?
# ? T ? ?
# *Treasures discovered: 1
# *Attempts Remaining: 4
#
# Enter row number: 2
# Enter column number: 1
# Empty Space (.)
# ? . ? R
# ? ? ? ?
# R . ? ?
# ? T ? ?
# *Treasures discovered: 1
# *Attempts Remaining: 3
#
# Enter row number: 2
# Enter column number: 2
# Empty Space (.)
# ? . ? R
# ? ? ? ?
# R . . ?
# ? T ? ?
# *Treasures discovered: 1
# *Attempts Remaining: 2
#
# Enter row number: 2
# Enter column number: 0
# *Error: Either your row and col are not in the range of 0-3. or you already explored that location.
#
# Enter row number:
# *Error: invalid literal for int() with base 10: ''
#
# Enter row number: 2
# Enter column number: 3
# Empty Space (.)
# ? . ? R
# ? ? ? ?
# R . . .
# ? T ? ?
# *Treasures discovered: 1
# *Attempts Remaining: 1
#
# Enter row number: 1
# Enter column number: 2
# You found a treasure! (T)
# ? . ? R
# ? ? T ?
# R . . .
# ? T ? ?
# *Treasures discovered: 2
# *Attempts Remaining: 0
#
# Game over! No more attempts left.
#
#10. Find third treasure on last attempt:
# Expect: treasures 3, attempts 0, Congrats! you have found all 3 treasures!
# Pass
# Output:
# Enter row number: 0
# Enter column number: 0
# You found a treasure! (T)
# T ? ? ?
# ? ? ? ?
# ? ? ? ?
# ? ? ? ?
# *Treasures discovered: 1
# *Attempts Remaining: 7
#
# Enter row number: 3
# Enter column number: 1
# You found a treasure! (T)
# T ? ? ?
# ? ? ? ?
# ? ? ? ?
# ? T ? ?
# *Treasures discovered: 2
# *Attempts Remaining: 6
#
# Enter row number: 2
# Enter column number: 0
# You uncovered a rock. (R)
# T ? ? ?
# ? ? ? ?
# R ? ? ?
# ? T ? ?
# *Treasures discovered: 2
# *Attempts Remaining: 5
#
# Enter row number: 2
# Enter column number: 1
# Empty Space (.)
# T ? ? ?
# ? ? ? ?
# R . ? ?
# ? T ? ?
# *Treasures discovered: 2
# *Attempts Remaining: 4
#
# Enter row number: 2
# Enter column number: 2
# Empty Space (.)
# T ? ? ?
# ? ? ? ?
# R . . ?
# ? T ? ?
# *Treasures discovered: 2
# *Attempts Remaining: 3
#
# Enter row number: 2
# Enter column number: 3
# Empty Space (.)
# T ? ? ?
# ? ? ? ?
# R . . .
# ? T ? ?
# *Treasures discovered: 2
# *Attempts Remaining: 2
#
# Enter row number: 0
# Enter column number: 3
# You uncovered a rock. (R)
# T ? ? R
# ? ? ? ?
# R . . .
# ? T ? ?
# *Treasures discovered: 2
# *Attempts Remaining: 1
#
# Enter row number: 1
# Enter column number: 2
# You found a treasure! (T)
# T ? ? R
# ? ? T ?
# R . . .
# ? T ? ?
# *Treasures discovered: 3
# *Attempts Remaining: 0
#
# Congrats! you have found all 3 treasures!
