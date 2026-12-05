numbers = [5, 8, 3, 5, 9, 8, 2, 7, 3, 10, 5, 2]
# Using loops and conditional statements:
# 1. Display all unique numbers (numbers that appear only once).
# 2. Display all duplicate numbers without displaying the same duplicate more than once.
# 3. Count how many times each number appears.
# 4. Identify the number with the highest frequency.
# 5. Display the numbers that appear exactly twice.
# Additional challenge: Solve this activity using nested loops. Do not use set() or
# count().
highest_count = 0
highest_num = 0
for i in sorted(numbers):
    count = 0
    for j in numbers:
        if i==j:
            count+= 1
    if count > highest_count:
        highest_count = count
        highest_num = i

# print(highest_num)