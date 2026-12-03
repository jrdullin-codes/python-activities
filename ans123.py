# /EXPECTED OUTPUT
# 1. Unique [7, 9, 10]
# 2. Duplicated numbers [2, 3, 5, 8]
# 3. Number counts [[2, 2] [3, 2] [5, 3] [7, 1] [8, 2] [9, 1] [10, 1]
# 4. Highest frequency number is 5
# 5. Display the numbers that appear exactly twice. [2, 3, 8]

from Fol123.Act.Act5.N1 import ans as n1
from Fol123.Act.Act5.N2 import ans as n2
from Fol123.Act.Act5.N3 import ans as n3

with open("ans123.txt", "w") as f:
    f.write(f"1. Unique {n1.unique}\n")
    f.write(f"2. Duplicated numbers {n2.duplicate}\n")
    f.write(f"3. Number counts {n3.number_count}")

with open("ans123.txt") as f:
    answer_123 = f.read()

print(answer_123)