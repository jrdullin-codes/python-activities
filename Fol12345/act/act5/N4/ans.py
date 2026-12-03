
# /EXPECTED OUTPUT
# 1. Unique [7, 9, 10]
# 2. Duplicated numbers [2, 3, 5, 8]
# 3. Number counts [[2, 2] [3, 2] [5, 3] [7, 1] [8, 2] [9, 1] [10, 1]
# 4. Highest frequency number is 5
# 5. Display the numbers that appear exactly twice. [2, 3, 8]

numbers = [5, 8, 3, 5, 9, 8, 2, 7, 3, 10, 5, 2]
highest_count = 0
highest_number = 0

for i in numbers:
    count = 0
    for j in numbers:
        if j==i:
            count += 1
    if count > highest_count:
        highest_count = count
        highest_number = i

# print(highest_number)