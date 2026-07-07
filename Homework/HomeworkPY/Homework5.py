# Problem 1: The Coordinate Generator (Nested For)

# Task: You are building a game board. Create a generic list called grid 
# and fill it with tuples representing coordinates (x, y).
# Iterate x from 0 to 2.
# Inside that, iterate y from 0 to 2.
# Result: [(0, 0), (0, 1), (0, 2), (1, 0), ...]

grad = []

for i in range(3):
    for j in range(3):
        grad.append((i, j))

print(grad)

#=====================================================================

# Problem 2: The "Curve" Calculator (Two-Pass Logic)

# The Task: You need to grade on a curve.
# First, find the highest score in the raw_scores list.
# Then, create a dictionary where the key is the Student Name and the value is their "Curved Score".
# The Formula: $Curved = (Raw / Highest) \times 100$.
# Input:

# students = ["Sam", "Jess", "Tom"]

# raw_scores = [80, 40, 100]

# Expected Output:

# {'Sam': 80.0, 'Jess': 40.0, 'Tom': 100.0}

students = ["Sam", "Jess", "Tom"]
raw_scores = [80, 40, 100]

highest_score = max(raw_scores)

curved_scores = {}

for i in range(len(students)):
    current_curved = (raw_scores[i] / highest_score) * 100
    curved_scores[students[i]] = current_curved

print(curved_scores)

#=====================================================================
# Problem 3: The Grid Rover (State Simulation)

# The Task: A robot starts at coordinates [0, 0] on a 3x3 grid (indices 0, 1, 2).
# You are given a list of moves: "N" (North/Up), "S" (South/Down), "E" (East/Right), "W" (West/Left).
# Process the moves.
# Constraint: If a move would push the robot off the grid 
# (e.g., going North from 0, or East from 2), ignore that move (do not update position).
# Print the final position.

# Input: moves = ["N", "E", "E", "E", "S", "S"]

# Logic check: N (Ignore, at top), E (0,1), E (0,2), E (Ignore, at wall), S (1,2), S (2,2).

# Expected Output: Final Position: [2, 2]

possition = [0,0]

Movements = {'N': (-1,0),
             'S': (1,0),
             'E': (0,1),
             'W':(0,-1)}

moves = ["N", "E", "E", "E", "S", "S"]

for move in moves:
    curren_position = [a + b for a, b in zip(possition, Movements[move])]
    
    if (0 <= curren_position[0] <= 2) and (0 <= curren_position[1] <= 2):
        possition = curren_position
        
print(possition)

#=====================================================================
# Problem 4: The "Diff" Checker

#  The Task: You have two lists: yesterday_stock and today_stock.
# Compare items at the same index using enumerate (to track Item ID).
# Create a dictionary changes.
# Only record an entry if the stock count changed.
# The value should be a tuple showing (yesterday_val, today_val).

# Input:
# yesterday = [50, 40, 100, 20]
# today = [50, 35, 105, 20]
# Expected Output:
# Python
# {1: (40, 35), 2: (100, 105)}

yesterday = [50, 40, 100, 20]
today = [50, 35, 105, 20]

changes = {}

for i, (yesterday_val, today_val) in enumerate(zip(yesterday, today)):
    if yesterday_val != today_val:
        changes[i] = (yesterday_val, today_val)

print(changes)

#=====================================================================
# Problem 5: The "Best Attempt" Logger (Boss Level)

# The Task: Students are allowed to take a test multiple times. 
# You have a list of names and a list of scores corresponding to those attempts.
# The lists are in chronological order.
# You need to create a dictionary final_results.
# The Rule: If a student appears again, only update their score in the dictionary 
# if the new score is higher than what is already stored.

# Input:
# names = ["Alice", "Bob", "Alice", "Charlie", "Bob"]
# scores = [80, 75, 90, 85, 60]
# Expected Output:
# Python
# {'Alice': 90, 'Bob': 75, 'Charlie': 85}

names = ["Alice", "Bob", "Alice", "Charlie", "Bob"]
scores = [80, 75, 90, 85, 60]

final_results = {}

for name, score in zip(names, scores):
    
    if name in final_results:
        if score > final_results[name]:
            final_results[name] = score
    else:
        final_results[name] = score

print(final_results)
