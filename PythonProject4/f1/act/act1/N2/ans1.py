numbers = [12, 5, 18, 7, 24, 3, 15, 10, 21, 8]
# Using a loop and conditional statements:
# 1. Display all numbers greater than 10.
# 2. Count how many numbers are even.
# 3. Calculate the sum of all odd numbers.
# 4. Find the largest and smallest numbers without using max() or min().
# 5. Display the average of all numbers.
ans = []
for i in numbers:
    if i % 2 == 0:
        ans.append(i)
ans2 = len(ans)
# print(ans2)