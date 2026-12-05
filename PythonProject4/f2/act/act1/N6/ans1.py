# Create a dictionary containing the names and grades of 8 students:
students = {
    "John": 85,
    "Maria": 92,
    "Peter": 74,
    "Anna": 89,
    "Mark": 65,
    "Sofia": 95,
    "James": 78,
    "Lisa": 81
}
# Using a loop and conditional statements:
# 1. Display the name and grade of every student.
# 2. Display students who received a grade of 85 or higher.
# 3. Count how many students passed (75 and above).
# 4. Count how many students failed (below 75).
# 5. Find the student with the highest grade without using max().
# 6. Calculate the class average.
ans= []
for i, j in students.items():
    if j > 0:
        ans.append(j)
ans1= sum(ans) / len(ans)
# print(ans1)