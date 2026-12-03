# /EXPECTED OUTPUT
# 1. Unique [7, 9, 10]
# 2. Duplicated numbers [2, 3, 5, 8]
# 3. Number counts [[2, 2] [3, 2] [5, 3] [7, 1] [8, 2] [9, 1] [10, 1]
# 4. Highest frequency number is 5
# 5. Display the numbers that appear exactly twice. [2, 3, 8]

from Fol345.Act.Act5.N3 import ans as n3
from Fol345.Act.Act5.N4 import ans as n4
from Fol345.Act.Act5.N5 import ans as n5

with open("ans345.txt", "w") as f:
    f.write(f"3. Number counts {n3.number_count}\n")
    f.write(f"4. Highest frequency number is {n4.highest_number}\n")
    f.write(f"5. Display the numbers that appear exactly twice. {n5.twice}\n")

with open("ans345.txt") as f:
    answer345 = f.read()

print(answer345)