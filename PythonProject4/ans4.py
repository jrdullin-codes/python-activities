from f4.act.act4.N1 import ans1 as n1
from f4.act.act4.N2 import ans1 as n2
from f4.act.act4.N3 import ans1 as n3
from f4.act.act4.N4 import ans1 as n4
from f4.act.act4.N5 import ans1 as n5
from f4.act.act4.N6 import ans1 as n6

with open("ans4.txt", "w") as f:
    f.write(f"1. {n1.ans}\n")
    f.write(f"2. {n2.ans}\n")
    f.write(f"3. {n3.upper}\n")
    f.write(f"   {n3.lower}\n")
    f.write(f"4. {n4.ans}\n")
    f.write(f"3. {n5.upper}\n")
    f.write(f"   {n5.lower}\n")
    f.write(f"6. {n6.count}")

with open("ans4.txt") as f:
    print(f.read())