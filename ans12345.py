# /EXPECTED OUTPUT
# 1. Unique [7, 9, 10]
# 2. Duplicated numbers [2, 3, 5, 8]
# 3. Number counts [[2, 2] [3, 2] [5, 3] [7, 1] [8, 2] [9, 1] [10, 1]
# 4. Highest frequency number is 5
# 5. Display the numbers that appear exactly twice. [2, 3, 8]

from Fol12345.act.act5.N1 import ans as n1
from Fol12345.act.act5.N2 import ans as n2
from Fol12345.act.act5.N3 import ans as n3
from Fol12345.act.act5.N4 import ans as n4
from Fol12345.act.act5.N5 import ans as n5

with open("answer12345.txt", "w") as f:
    f.write(f"1. Unique {n1.unique}\n")
    f.write(f"2. Duplicated numbers {n2.duplicate}\n")
    f.write(f"3. Number counts {n3.number_count}\n")
    f.write(f"4. Highest frequency number is {n4.highest_number}\n")
    f.write(f"5. Display the numbers that appear exactly twice. {n5.twice}\n")

with open("answer12345.txt") as f:
    answer12345 = f.read()

print(answer12345)