# Problem 1: The Gatekeeper (Break/Continue)

# Task: Loop through the numbers 1 to 20.

# If the number is divisible by 5, pass (do nothing).

# If the number is 17, break the loop entirely.

# Otherwise, print the number.

for i in range(1, 21):
    if i % 5 == 0:
        continue
    elif i == 17:
        break
    else:
        print(f"current number is {i}")


#=================================================================
# Problem 2: The Specific Deleter
# Task: You have a list: items = ["apple", "remove", "banana", "remove", "cherry"]. Use a while loop to find every instance of the string "remove" and delete it from the list.

# Hint: Be careful! Deleting items while looping with indices can be tricky.

items = ["apple", "remove", "banana", "remove", "cherry"]
new_items = []

for i in range(len(items)):
    if items[i] != "remove":
        new_items.append(items[i])

print(new_items)


#=================================================================
# Problem 3: List Filter & Reverse
# Task: Given a list of mixed numbers data = [10, -3, 25, -9, 0, 12], create a new list that contains only the positive numbers, but in reverse order from how they appeared in the original list.

data = [10, -3, 25, -9, 0, 12]
pos_data = []

for number in data:
    if number > 0:
        pos_data.append(number)

pos_data = pos_data[::-1]
print(pos_data)

#=================================================================

# Problem 4: The "Even" Indexer

# Task: Create a new list that contains only the elements from my_list = ["a", "b", "c", "d", "e", "f"] that are located at even index positions (0, 2, 4...). You must use a for loop and range().

my_list = ["a", "b", "c", "d", "e", "f"] 

even_index_list = []

for i in range(len(my_list)):
    if i % 2 == 0:
        even_index_list.append(my_list[i])

print(even_index_list)

#=================================================================
# Problem 5: The Shopping Cart Sum

# Task: A user provides prices one by one. If they enter a negative price, it's an error—use continue to skip it. If they enter 0, stop the input. Store the valid prices in a list and, at the end, print the list and the total sum.

arr = []
sum = 0

while True:
    number = int(input("Enter a possitive number, or 0 if you want to stop"))

    if number > 0:
        arr.append(number)
        sum += number
    elif number < 0:
        continue
    else:
        break

print(arr)
print(sum)

#=================================================================

# 🏆 The Bonus: The Peak Finder (Extra Hard)

# The Scenario: You are given a list of heights: altitudes = [100, 120, 110, 130, 150, 140, 160]. The Task: Find all "peaks." A peak is a number that is greater than the number before it AND greater than the number after it.

# Store these peaks in a new list.

# Logic Constraint: You cannot use built-in functions like max(). You must use a loop and index comparisons.

altitudes = [100, 120, 110, 130, 150, 140, 160]
peaks = []

for i in range(len(altitudes)):
    if i == 0:
        if altitudes[i] > altitudes[i + 1] and altitudes[i] > altitudes[-1]:
            peaks.append(altitudes[i])
    elif i == len(altitudes) - 1:
        if altitudes[i] > altitudes[i - 1] and altitudes[i] > altitudes[0]:
            peaks.append(altitudes[i])
    else:
        if altitudes[i] > altitudes[i - 1] and altitudes[i] > altitudes[i + 1]:
            peaks.append(altitudes[i])

print(peaks)
