from f3.act.act3.N1 import ans1 as n1
from f3.act.act3.N2 import ans1 as n2
from f3.act.act3.N3 import ans1 as n3
from f3.act.act3.N4 import ans1 as n4
from f3.act.act3.N5 import ans1 as n5
from f3.act.act3.N6 import ans1 as n6

with open("ans3.txt", "w") as f:
    f.write(f"1. {n1.ans}\n")
    f.write(f"2. {n2.ans}\n")
    f.write(f"3. {n3.ans}\n")
    f.write(f"4. {n4.ans}\n")
    f.write(f"5. {n5.ans}\n")
    f.write(f"6. {n6.ans}")

with open("ans3.txt") as f:
    print(f.read())