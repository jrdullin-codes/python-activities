
import os

# Initialize variables
passed = 0
failed = 0

all_students = []       # Stores all imported student names
student_records = []    # Stores student name, score, and status


# INPUT CLASS INFORMATION
subject = input("Enter a subject: ")
teacher = input("Enter a teacher: ")
grade = int(input("Enter a grade: "))
section = input("Enter a section: ")

# Gets the total number of test items
test_over = int(input("Enter the overall items: "))

# Calculates the passing score (75%)
passing_score = test_over * 0.75


# AUTOMATICALLY DETECT STUDENT.TXT
if os.path.exists("student.txt"):

    print("\nStudent file detected!")

    # Opens student.txt in read mode
    with open("student.txt", "r") as file:

        # Reads all lines from the file
        lines = file.readlines()

        start_reading = False

        # Reads the student names
        for line in lines:

            # Detects the student list heading
            # .lower() ignores capitalization differences
            if line.strip().lower() == "list of all students:":

                start_reading = True
                continue

            # Imports the names after the heading
            if start_reading:

                name = line.strip()

                # Ignores empty lines
                if name:
                    all_students.append(name)


else:

    print("\nStudent file not found!")


# CHECK IF THE STUDENT LIST IS EMPTY
if not all_students:

    print("\nNo students found in student.txt!")
    print("Please check your student list.")

    exit()


# DISPLAY IMPORTED STUDENTS
print("\nLIST OF STUDENTS")

for name in all_students:

    print(name)


# COUNTS THE TOTAL STUDENTS
student_ranges = len(all_students)

print("\nTotal Students:", student_ranges)


# ENTER STUDENT SCORES
for student_name in all_students:

    # Displays only the student's name
    print(f"\nStudent: {student_name}")

    # Gets the student's score
    score = int(input("Enter score: "))

    # CHECK IF THE STUDENT PASSED OR FAILED
    if score >= passing_score:

        status = "PASSED"

        # Increases passed counter
        passed += 1

    else:

        status = "FAILED"

        # Increases failed counter
        failed += 1

    # Stores name, score, and status together
    student_records.append((student_name, score, status))


# CALCULATE PASSING AND FAILING PERCENTAGES
passing_percentage = (passed / student_ranges) * 100

failing_percentage = (failed / student_ranges) * 100


# CREATE THE CLASS RECORD TEXT FILE
filename = f"{subject}_{grade}{section}_class_record.txt"

with open(filename, "w") as file:

    # WRITE CLASS INFORMATION
    file.write(f"""Subject: {subject}
Teacher: {teacher}
Grade and Section: {grade} - {section}

Overall Items: {test_over}
Passing Score: {passing_score}

LIST OF STUDENTS

""")

    # WRITE STUDENT NAME, SCORE, AND STATUS
    for name, score, status in student_records:

        file.write(f"{name} - {score} - {status}\n")


    # WRITE CLASS SUMMARY
    file.write(f"""

CLASS SUMMARY

Total Students: {student_ranges}
Total Passed: {passed}
Total Failed: {failed}

Passing Percentage: {passing_percentage:.2f}%
Failing Percentage: {failing_percentage:.2f}%
""")


# DISPLAY FINAL RESULTS
print("\n================================")
print("CLASS RECORD SUCCESSFULLY SAVED!")
print("================================")

print("Total Students:", student_ranges)
print("Total Passed:", passed)
print("Total Failed:", failed)

print("\nFile created:", filename)
