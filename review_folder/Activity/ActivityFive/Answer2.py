# Activity 5 – Duplicate Number Detector (List)

# 1. Display all unique numbers (numbers that appear only once).

# numbers = [5, 8, 3, 5, 9, 8, 2, 7, 3, 10, 5, 2]
# unique = []
#
# for i in range(len(numbers)):
#     count = 0
#
#     for j in range(len(numbers)):
#         if numbers[j] == numbers[i]:
#             count += 1
#
#     if count == 1:
#         unique.append(numbers[i])
#
# unique.sort()
# print(f"Unique, {unique}")

# 2. Display all duplicate numbers without displaying the same duplicate more than once.
# numbers = [5, 8, 3, 5, 9, 8, 2, 7, 3, 10, 5, 2]
# duplicate = []
#
# for i in range (len(numbers)):
#     count = 0
#
#     for j in range (len(numbers)):
#         if numbers[i] == numbers[j]:
#             count += 1
#
#         if count == 2 and numbers[i] not in duplicate:
#             duplicate.append(numbers[i])
#
# duplicate.sort()
# print("Duplicated numbers", duplicate)


# 3. Count how many times each number appears.
# numbers = [5, 8, 3, 5, 9, 8, 2, 7, 3, 10, 5, 2]
# repeat = {}
# for i in numbers:
#     total = 0
#     for j in numbers:
#         if i == j:
#             total += 1
#     repeat[i] = total
#
# print(repeat)

# 4. Identify the number with the highest frequency.

# numbers = [5, 8, 3, 5, 9, 8, 2, 7, 3, 10, 5, 2]
# highest_count = 0
# highest_number = 0
#
# for i in range (len(numbers)):
#     count = 0
#
#     for j in range(len(numbers)):
#         if numbers[i] == numbers[i]:
#             count += 1
#
#         if count > highest_count:
#             highest_count = count
#             highest_number = numbers[i]
#
# print(highest_number)

# 5. Display the numbers that appear exactly twice.

numbers = [5, 8, 3, 5, 9, 8, 2, 7, 3, 10, 5, 2]
twice = []

for i in range(len(numbers)):
    count = 0
    for j in range(len(numbers)):
        if numbers[i] == numbers[j]:
            count += 1
             


# /EXPECTED OUTPUT
# 1. Unique [7, 9, 10]
# 2. Duplicated numbers [2, 3, 5, 8]
# 3. Number counts [2, 3, 5, 7, 8, 9, 10]
# 4. Highest frequency number is 5
# 5. Display the numbers that appear exactly twice. [2, 3, 8]