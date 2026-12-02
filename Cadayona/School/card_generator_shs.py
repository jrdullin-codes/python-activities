
# ==========================================================
# TANGUB CITY NATIONAL HIGH SCHOOL
# STUDENT PROGRESS REPORT CARD AND COG GENERATOR
# ==========================================================

print("=" * 60)
print("       TANGUB CITY NATIONAL HIGH SCHOOL")
print("           STUDENT RECORD SYSTEM")
print("=" * 60)

# ==========================================================
# 1. STUDENT PERSONAL INFORMATION
# ==========================================================

print("\nSTUDENT PERSONAL INFORMATION")
print("-" * 60)

first_name = input("Enter student first name: ")
middle_name = input("Enter student middle initial or middle name: ")
last_name = input("Enter student last name: ")

age = int(input("Enter student age: "))
birthday = input("Enter birthday: ")
gender = input("Enter gender: ")

grade_level = input("Enter grade level: ")
section = input("Enter section: ")

school_year = input("Enter school year: ")
lrn = input("Enter student LRN: ")

strand = input("Enter strand: ")
curriculum = input("Enter current curriculum: ")

student_name = f"{last_name}, {first_name} {middle_name}"
filename = f"{first_name}_{last_name}"

# ==========================================================
# 2. SUBJECTS AND GRADES
# ==========================================================

print("\nSTUDENT FIRST TERM GRADES")
print("-" * 60)

subjects = []
grades = []

subject_range = int(input("Enter number of subjects: "))

for i in range(subject_range):

    print(f"\nSUBJECT {i + 1}")

    subject = input("Enter subject name: ")
    grade = float(input("Enter grade: "))

    subjects.append(subject)
    grades.append(grade)

# ==========================================================
# 3. GENERAL AVERAGE CALCULATION
# ==========================================================

if len(grades) > 0:
    general_average = sum(grades) / len(grades)
else:
    general_average = 0

# ==========================================================
# 4. STUDENT PROGRESS REPORT CARD
# ==========================================================

with open(f"{filename}_Progress_Report_Card.txt", "w") as file:

    file.write("""
============================================================
             TANGUB CITY NATIONAL HIGH SCHOOL
                       Mantic, Tangub City

                  STUDENT PROGRESS REPORT CARD
============================================================

PERSONAL INFORMATION
------------------------------------------------------------

""")

    file.write(f"Name: {student_name}\n")
    file.write(f"Age: {age}\n")
    file.write(f"Birthday: {birthday}\n")
    file.write(f"Gender: {gender}\n")
    file.write(f"School Year: {school_year}\n")
    file.write(f"Grade and Section: {grade_level} - {section}\n")
    file.write(f"Strand: {strand}\n")
    file.write(f"LRN: {lrn}\n")
    file.write(f"Curriculum: {curriculum}\n")

    file.write("""
============================================================
                     FIRST TERM GRADES
============================================================

""")

    file.write(f"{'SUBJECT':<40} {'GRADE':>10}\n")
    file.write("-" * 52 + "\n")

    for i in range(subject_range):
        file.write(f"{subjects[i]:<40} {grades[i]:>10.2f}\n")

    file.write("\n")
    file.write("=" * 52 + "\n")

    file.write(f"GENERAL AVERAGE: {general_average:.2f}\n")

    file.write("""
============================================================

                    CLASS ADVISER'S REMARKS

____________________________________________________________

____________________________________________________________

____________________________________________________________


CLASS ADVISER:

______________________________

PARENT/GUARDIAN:

______________________________

============================================================
                 END OF PROGRESS REPORT CARD
============================================================
""")

# ==========================================================
# 5. CERTIFICATE OF GRADES (COG)
# ==========================================================

with open(f"{filename}_Certificate_of_Grades.txt", "w") as file:

    file.write("""
============================================================
             TANGUB CITY NATIONAL HIGH SCHOOL
                       Mantic, Tangub City

                   CERTIFICATE OF GRADES
============================================================

""")

    file.write(f"School Year: {school_year}\n\n")

    file.write("STUDENT INFORMATION\n")
    file.write("-" * 60 + "\n")

    file.write(f"Name: {student_name}\n")
    file.write(f"Age: {age}\n")
    file.write(f"Birthday: {birthday}\n")
    file.write(f"Gender: {gender}\n")
    file.write(f"Grade and Section: {grade_level} - {section}\n")
    file.write(f"Strand: {strand}\n")
    file.write(f"LRN: {lrn}\n")
    file.write(f"Curriculum: {curriculum}\n")

    file.write("""
============================================================
                     FIRST TERM GRADES
============================================================

""")

    file.write(f"{'SUBJECT':<40} {'GRADE':>10}\n")
    file.write("-" * 52 + "\n")

    for i in range(subject_range):
        file.write(f"{subjects[i]:<40} {grades[i]:>10.2f}\n")

    file.write("\n")
    file.write("=" * 52 + "\n")

    file.write(f"GENERAL AVERAGE: {general_average:.2f}\n")

    file.write("""
============================================================

This is to certify that the student named above
has obtained the grades indicated in this
Certificate of Grades for the stated school year.

Issued this _____ day of ______________, 20____,
at Tangub City National High School,
Mantic, Tangub City.


CERTIFIED BY:


______________________________
Class Adviser


______________________________
School Principal


                  OFFICIAL SCHOOL SEAL

============================================================
                  END OF CERTIFICATE
============================================================
""")

# ==========================================================
# 6. GENERATION SUMMARY
# ==========================================================

print("\n")
print("=" * 60)
print("           DOCUMENTS SUCCESSFULLY GENERATED!")
print("=" * 60)

print(f"\nStudent Name: {student_name}")
print(f"Grade and Section: {grade_level} - {section}")
print(f"Strand: {strand}")
print(f"School Year: {school_year}")

print("\nGRADES SUMMARY")
print("-" * 60)

for i in range(subject_range):
    print(f"{subjects[i]:<35} {grades[i]:.2f}")

print("-" * 60)
print(f"GENERAL AVERAGE: {general_average:.2f}")

print("\nGENERATED FILES:")
print(f"1. {filename}_Progress_Report_Card.txt")
print(f"2. {filename}_Certificate_of_Grades.txt")

print("\nBoth documents have been saved successfully!")
print("Check your Python program's folder.")
print("=" * 60)