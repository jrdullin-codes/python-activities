# numbers = [5, 8, 3, 5, 9, 8, 2, 7, 3, 10, 5, 2]

# Activity One = 1. Display all unique numbers (numbers that appear only once).

numbers = [5, 8, 3, 5, 9, 8, 2, 7, 3, 10, 5, 2]
unique = []

for i in range(len(numbers)):
    count = 0

    for j in range(len(numbers)):
        if numbers[i] == numbers[j]:
            count += 1

    if count == 1:
        unique.append(numbers[i])

unique.sort()
print("1. Unique ", unique)

# Activity Two = 2. Display all duplicate numbers without displaying the same duplicate more than once.

# numbers = [5, 8, 3, 5, 9, 8, 2, 7, 3, 10, 5, 2]
# duplicates = []
#
# for i in range(len(numbers)):
#
#     count = 0
#
#     for j in range(len(numbers)):
#         if numbers[i] == numbers[j]:
#             count += 1
#
#     if count > 1:
#         if numbers[i] not in duplicates:
#             duplicates.append(numbers[i])
#
# duplicates.sort()
# print("2. Duplicated numbers", duplicates)

# Activity Three = 3. Count how many times each number appears.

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

# print("3. Number counts", number_counts)

# Activity Four = 4. Identify the number with the highest frequency.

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

# print("4. Highest frequency number is", highest_number)

# Activity Five = 5. Display the numbers that appear exactly twice.

# numbers = [5, 8, 3, 5, 9, 8, 2, 7, 3, 10, 5, 2]
# twice = []
#
# for i in range(len(numbers)):
#
#     count = 0
#
#     for j in range(len(numbers)):
#         if numbers[i] == numbers[j]:
#             count += 1
#
#     if count == 2:
#         if numbers[i] not in twice:
#             twice.append(numbers[i])
#
# twice.sort()
# print("5. Display the numbers that appear exactly twice.", twice)

# Additional challenge: Solve this activity using nested loops. Do not use set() or
# count()