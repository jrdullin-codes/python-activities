from Folder.Activity.ActivityFive import Answer as ans5

with open("Answer.txt", "w") as f:
    f.write(f"1. Unique {ans5.unique}\n")
    f.write(f"2. Duplicated numbers {ans5.duplicates}\n")
    f.write(f"3. Number counts {ans5.shown}\n")
    f.write(f"4. Highest frequency number is {ans5.highest_number}\n")
    f.write(f"5. Display the numbers that appear exactly twice. {ans5.twice}")

with open("Answer.txt") as f:
    print(f.read())