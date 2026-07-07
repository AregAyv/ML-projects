# Problem 1: The Coordinate Generator (Nested For)

# Topic: Nested for loops, append.

# Task: You are building a game board. Create a generic list called grid and fill it with tuples representing coordinates (x, y).

# Iterate x from 0 to 2.

# Inside that, iterate y from 0 to 2.

# Result: [(0, 0), (0, 1), (0, 2), (1, 0), ...]

cordinat_list = []

for i in range(3):
    for j in range(3):
        cordinat_list.append((i, j))

print(cordinat_list)

#================================================================================================================

# Problem 2: The "Clipped" Normalizer


# The Scenario: You are processing sensor data stored in a matrix (list of lists). The sensors have two quirks:

# They sometimes produce "noise" (negative numbers) which must be ignored completely.

# They sometimes "spike" too high. Any valid number over 50 should be capped (set) to 50.

# The Data: readings = [[10, 55, 5], [2, 60, 100], [0, -5, 25]]

# The Task: Create a single flat list called clean_data where:

# Negative numbers are removed.

# Numbers greater than 50 are replaced with 50.

# Numbers between 0 and 50 are kept as they are.

# Target Result: [10, 50, 5, 2, 50, 50, 0, 25]

readings = [[10, 55, 5], [2, 60, 100], [0, -5, 25]]
clean_data = []

for arr in readings:
    for number in arr:
        if number > 50:
            clean_data.append(50)
        elif number < 0:
            continue
        else:
            clean_data.append(number)

print(clean_data)

#================================================================================================================

# Problem 3: The Warehouse Cleaner (Nested While + Remove)

# Topic: Nested while loops, remove.

# Task: You have a list of shelves, where each shelf is a list of items: warehouse = [["item", "broken", "item"], ["broken", "item"], ["item", "item"]]

# Use a while loop to go through the warehouse.

# Inside, use another while loop (or count check) to remove every instance of "broken" from the current shelf.

# Constraint: Do not create a new list; modify warehouse directly.

warehouse = [["item", "broken", "item"], ["broken", "item"], ["item", "item"]]


i = 0
while i < len(warehouse):
    j = 0
    while j < len(warehouse[i]):
        if warehouse[i][j] == "broken":
            del warehouse[i][j]
        else:
            j+=1
   
    if len(warehouse[i]) == 0:
        del warehouse[i]
    else:
        i+=1

print(warehouse)

#================================================================================================================

# Problem 4: The Priority Merger (Extend & Insert)

# Topic: for loop, extend, insert.

# Task: You have a main task list: tasks = ["Check Email", "Call Client"]. You have a set of new projects: projects = [["Fix Bug", "Test Code"], ["Write Docs", "Push Update"]].

# Loop through the projects list.

# For the first sub-list, use insert to add its items to the beginning of tasks (index 0).

# For the subsequent sub-lists, use extend to add them to the end of tasks.

# Hint: You might need enumerate or an index tracker to know if it's the first project.

tasks = ["Check Email", "Call Client"]
projects = [["Fix Bug", "Test Code"], ["Write Docs", "Push Update"]]


for i in range(len(projects)):
    if i == 0:
        for new_task in projects[i]:
            tasks.insert(0, new_task)
        continue

    tasks.extend(projects[i])

print(tasks)

#================================================================================================================

# Problem 5: The Matrix Transpose (Logic)

# Topic: Nested for loops, indexing.

# Task: Swap the rows and columns of this matrix: matrix = [[1, 2], [3, 4], [5, 6]] (3 rows, 2 columns).

# Create a new list called transposed.

# The result should look like: [[1, 3, 5], [2, 4, 6]] (2 rows, 3 columns).

# Hint: You need to loop through columns first, then row

matrix = [[1, 2], [3, 4], [5, 6]]

#solution 1
transposed = [[matrix[j][i] for j in range(len(matrix))] for i in range(len(matrix[j]))]

print(transposed)

#soultion 2
transposed2 = []

for j in range(len(matrix[0])):
    row = []
    for i in range(len(matrix)):
        row.append(matrix[i][j])
    transposed2.append(row)


print(transposed2)

#================================================================================================================

# 🏆 Bonus: The Spiral Matrix (Hard)

# Task: Create a 3x3 matrix [[1, 2, 3], [4, 5, 6], [7, 8, 9]] using a single list comprehension, but here is the catch:

# You must generate the numbers mathematically based on row i and column j indices.

matrix = [[], [], []]

for i in range(3):
    for j in range(3):
        current_number = 1 + (3 * i) + j
        matrix[i].append(current_number)

print(matrix)