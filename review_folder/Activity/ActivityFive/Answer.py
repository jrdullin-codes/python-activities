# Activity 5 – Duplicate Number Detector (List)

# 1. Display all unique numbers (numbers that appear only once).

# numbers = [5, 8, 3, 5, 9, 8, 2, 7, 3, 10, 5, 2]
# unique = []
#
# for i in range(len(numbers)):
#     counter = 0
#
#     for j in range(len(numbers)):
#         if numbers[j] == numbers[i]:
#             counter += 1
#
#     if counter == 1:
#         unique.append(numbers[i])
#
# unique.sort()
# print(f"Unique, {unique}")

# 2. Display all duplicate numbers without displaying the same duplicate more than once.

# numbers = [5, 8, 3, 5, 9, 8, 2, 7, 3, 10, 5, 2]
# duplicate = []
#
# for i in range(len(numbers)):
#     counter = 0
#
#     for j in range(len(numbers)):
#         if numbers[j] == numbers[i]:
#             counter += 1
#
#     if counter == 2 and numbers[i] not in duplicate:
#         duplicate.append(numbers[i])
#
# duplicate.sort()
# print(f"Duplicated numbers, {duplicate}")

# 3. Count how many times each number appears.

# numbers = [5, 8, 3, 5, 9, 8, 2, 7, 3, 10, 5, 2]
# shown = []
#
# for i in range(len(numbers)):
#     if numbers[i] not in shown:
#         shown.append(numbers[i])
#
# shown.sort()
#
# number_counts = {}
#
# for i in range(len(shown)):
#     count = 0
#
#     for j in range(len(numbers)):
#         if shown[i] == numbers[j]:
#             count += 1
#             number_counts[shown[i]] = count
#
# print(f"Number counts",number_counts)

# 4. Identify the number with the highest frequency.

# numbers = [5, 8, 3, 5, 9, 8, 2, 7, 3, 10, 5, 2]
# highest_count = 0
# highest_index = 0
#
# for i in range (len(numbers)):
#     count = 0
#
#     for j in range (len(numbers)):
#         if numbers[i] == numbers[j]:
#             count += 1
#
#         if count > highest_count:
#             highest_count = count
#             highest_number = numbers[i]
#
# print(f"The highest number is {highest_number}")

# 5. Display the numbers that appear exactly twice.

# numbers = [5, 8, 3, 5, 9, 8, 2, 7, 3, 10, 5, 2]
# twice = []
#
# for i in range(len(numbers)):
#     count = 0
#
#     for j in range(len(numbers)):
#         if numbers[j] == numbers[i]:
#             count += 1
#
#     if count == 2:
#         if numbers[i] not in twice:
#             twice.append(numbers[i])
#
# twice.sort()
# print(twice)


# The list of numbers we want to analyze
# Create the following list:
# Using loops and conditional statements:
# Additional challenge: Solve this activity using nested loops. Do not use set() or
# count().

# /EXPECTED OUTPUT
# 1. Unique [7, 9, 10]
# 2. Duplicated numbers [2, 3, 5, 8]
# 3. Number counts [2, 3, 5, 7, 8, 9, 10]
# 4. Highest frequency number is 5
# 5. Display the numbers that appear exactly twice. [2, 3, 8]

# numbers = [5, 8, 3, 5, 9, 8, 2, 7, 3, 10, 5, 2]
# shown = []
#
# for i in range(len(numbers)):
#     if numbers[i] not in shown:
#         shown.append(numbers[i])
#
# shown.sort()
#
# number_counts = {}
#
# for i in range(len(shown)):
#
#     count = 0
#
#     for j in range(len(numbers)):
#         if shown[i] == numbers[j]:
#             count += 1
#
#     number_counts[shown[i]] = count
#
# print(f"Number counts",number_counts)

# numbers = [5, 8, 3, 5, 9, 8, 2, 7, 3, 10, 5, 2]
# highest_number = 0
# highest_count = 0
#
# for i in range(len(numbers)):
#
#     count = 0
#
#     for j in range(len(numbers)):
#         if numbers[i] == numbers[j]:
#             count += 1
#
#     if count > highest_count:
#         highest_count = count
#         highest_number = numbers[i]
#
# print("4. Highest frequency number is", highest_number)