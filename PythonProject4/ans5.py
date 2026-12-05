from f5.act.act5.N1 import ans1 as n1
from f5.act.act5.N2 import ans1 as n2
from f5.act.act5.N3 import ans1 as n3
from f5.act.act5.N4 import ans1 as n4
from f5.act.act5.N5 import ans1 as n5

with open("ans5.txt", "w") as f:
    f.write(f"1. {n1.uniq}\n")
    f.write(f"2. {n2.dup}\n")
    f.write(f"3. {n3.num_count}\n")
    f.write(f"4. {n4.highest_num}\n")
    f.write(f"5. {n5.twice}\n")

with open("ans5.txt") as f:
    print(f.read())