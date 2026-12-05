from f1.act.act1.N1 import ans1 as n1
from f1.act.act1.N2 import ans1 as n2
from f1.act.act1.N3 import ans1 as n3
from f1.act.act1.N4 import ans1 as n4
from f1.act.act1.N5 import ans1 as n5

with open("ans1.txt", "w") as f:
    f.write(f"1. {n1.ans}\n")
    f.write(f"2. {n2.ans}\n")
    f.write(f"3. {n3.ans}\n")
    f.write(f"4. {n4.high}\n")
    f.write(f"   {n4.low}\n")
    f.write(f"5. {n5.ans}")

with open("ans1.txt") as f:
    print(f.read())