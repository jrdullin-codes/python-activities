
# /EXPECTED OUTPUT
# 1. Unique [7, 9, 10]
# 2. Duplicated numbers [2, 3, 5, 8]
# 3. Number counts [[2, 2] [3, 2] [5, 3] [7, 1] [8, 2] [9, 1] [10, 1]
# 4. Highest frequency number is 5
# 5. Display the numbers that appear exactly twice. [2, 3, 8]

numbers = [5, 8, 3, 5, 9, 8, 2, 7, 3, 10, 5, 2]
shown = []
for i in numbers:
    if i not in shown:
        shown.append(i)

shown.sort()
number_count = []

for i in shown:
    count = 0
    for j in numbers:
        if i == j:
            count += 1

    number_count.append([i, count])

number_count.sort()
# print(number_count)