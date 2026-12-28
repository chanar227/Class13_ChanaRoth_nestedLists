# MCON 141 — Class 12 — FC — Nested Lists Quiz
# Name: Chana Roth
# Suggested working time: 30 minutes; 100 points. Complete independently. No AI or human assistance. Write predictions before executing code. Use only concepts covered in class. Run your code to verify your work. Replace each pass with your own code.

# %%
# 1. Understand the structure (10 points)
# Without running the code first, write in comments: (a) number of rows, (b) number of
# columns, (c) value of tiles[1], (d) value of tiles[2][0]. Then use print statements to
# verify.

tiles = [["A", "B", "C"],
         ["D", "E", "F"],
         ["G", "H", "I"]]
# Answers and verification: A) There are 3 numbers of rows B) There are 3 numbers of columns C) ["D", "E", "F"] D) G
#print statements to verify:
print("Rows:", len(tiles))
print("Columns:", len(tiles[0]))
print(tiles[1])
print(tiles[2][0])


# %%
# 2. Retrieve elements (15 points)
# Using only indexing and string concatenation, print the word SUN from the grid. Then print
# the element in the last row and first column using nonnegative indices.

letters = [["S", "A", "N"],
           ["B", "U", "E"],
           ["T", "O", "P"]]
# Your code:
print(letters[0][0] + letters[1][1] + letters[0][2])
print(letters[2][0])

# %%
# 3. Create and update a grid (20 points)
# Create a nested list with two rows and three columns, initially containing zeros. Change
# the element in row 1, column 2 to 9. Print the resulting nested list.

# Your code:
nest = [
    [0,0,0],
    [0,0,0]
]
nest[0][1] = 9
print(nest)

# %%
# 4. Trace nested loops (15 points)
# Predict the exact output in comments before running the code. Explain in one sentence what
# the inner loop does. Then run to check.

numbers = [[2, 5], [4, 1]]
# Prediction and explanation:
# Output:
# 4
# 10
# 8
# 2
# Explanation: The inner loop goes through each number in a row and multiplies it by 2, then prints.

for row in numbers:
    for value in row:
        print(value * 2)


# %%
# 5. Correct an indexing error (15 points)
# The programmer wants the first element in the second row. The current code prints the
# wrong value. Explain the mistake in a comment and correct the print statement.

scores = [[10, 20, 30], [40, 50, 60]]
#print(scores[0][1])
#this is a mistake bec the programmer wants first element in second row which would be [1][0] - the mistake is that row has to be written first then element/column.
print(scores[1][0])

# %%
# 6. Count stars (25 points)
# Complete count_stars(board) so that it returns the number of "*" elements anywhere in the
# nested list. Use nested loops and a counter. Do not print inside the function. Call the
# function and print its result for the supplied board and for [[".", "."]]. Expected
# results: 3 and 0.

stars = [["*", ".", "*"],
         [".", "*", "."]]

def count_stars(board):
    count = 0
    for row in board:
        for star in row:
            if star == "*":
                count += 1
    return count

# Write your function calls below.
print(count_stars(stars))
print(count_stars([[".", "."]]))

