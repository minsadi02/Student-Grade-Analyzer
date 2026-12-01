import json
import os
# ==========================================
# STUDENT GRADE ANALYZER
# Week 1 - Python Project
# ==========================================


# Store multiple students
# Student data file
DATA_FILE = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "students.json"
)


# Load saved student records
def load_students():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r", encoding="utf-8") as file:
            return json.load(file)

    return []


# Save student records
def save_students():
    with open(DATA_FILE, "w", encoding="utf-8") as file:
        json.dump(students, file, indent=4)


# Load existing students
students = load_students()


# Display application header
def display_header():
    print("=" * 65)
    print("                  STUDENT GRADE ANALYZER")
    print("                Academic Performance System")
    print("=" * 65)


# Collect student information
def get_student_details():

    while True:
        name = input("Enter student name: ").strip()

        if name:
            break

        print("Student name cannot be empty.")

    while True:
        student_id = input("Enter student ID: ").strip().upper()

        if not student_id:
            print("Student ID cannot be empty.")
            continue

        duplicate = False

        for student in students:
            if student["student_id"] == student_id:
                duplicate = True
                break

        if duplicate:
            print("Student ID already exists. Enter another ID.")
        else:
            break

    subjects = [
        "Mathematics",
        "English",
        "Science",
        "ICT",
        "History"
    ]

    marks = {}

    print("\nEnter marks for each subject:")

    for subject in subjects:

        while True:

            try:
                mark = float(input(f"{subject}: "))

                if 0 <= mark <= 100:
                    marks[subject] = mark
                    break

                else:
                    print("Please enter marks between 0 and 100.")

            except ValueError:
                print("Invalid input. Please enter a number.")

    student = {
        "name": name,
        "student_id": student_id,
        "marks": marks
    }

    return student


# Determine grade and performance
def calculate_grade(average):

    if average >= 75:
        return "A", "Excellent"

    elif average >= 65:
        return "B", "Very Good"

    elif average >= 55:
        return "C", "Good"

    elif average >= 40:
        return "S", "Satisfactory"

    else:
        return "F", "Needs Improvement"


# Calculate academic results
def calculate_results(student):

    marks = student["marks"]

    total = sum(marks.values())
    average = total / len(marks)

    grade, performance = calculate_grade(average)

    if all(mark >= 40 for mark in marks.values()):
        status = "PASS"
    else:
        status = "FAIL"

    student["total"] = total
    student["average"] = average
    student["grade"] = grade
    student["status"] = status
    student["performance"] = performance

    return student


# Display professional student performance report
def display_results(student):

    marks = student["marks"]

    highest_subject = max(marks, key=marks.get)
    lowest_subject = min(marks, key=marks.get)

    highest_mark = marks[highest_subject]
    lowest_mark = marks[lowest_subject]

    passed_subjects = sum(
        1 for mark in marks.values() if mark >= 40
    )

    failed_subjects = len(marks) - passed_subjects

    print("\n" + "=" * 65)
    print("              STUDENT PERFORMANCE REPORT")
    print("=" * 65)

    print(f"Student Name : {student['name'].title()}")
    print(f"Student ID   : {student['student_id']}")

    print("-" * 65)

    print(f"{'Subject':<20}{'Marks':<12}{'Grade':<12}{'Status'}")

    print("-" * 65)

    for subject, mark in marks.items():

        grade, performance = calculate_grade(mark)

        status = "PASS" if mark >= 40 else "FAIL"

        print(f"{subject:<20}{mark:<12.2f}{grade:<12}{status}")

    print("-" * 65)

    # Academic summary
    print("\nACADEMIC SUMMARY")
    print("-" * 65)

    maximum = len(marks) * 100

    print(f"Total Marks      : {student['total']:.2f} / {maximum}")
    print(f"Average Marks    : {student['average']:.2f}%")
    print(f"Overall Grade    : {student['grade']}")
    print(f"Overall Status   : {student['status']}")
    print(f"Performance      : {student['performance']}")
    print(f"Passed Subjects  : {passed_subjects}")
    print(f"Failed Subjects  : {failed_subjects}")

    # Performance analysis
    print("\nPERFORMANCE ANALYSIS")
    print("-" * 65)

    print(f"Highest Mark     : {highest_mark:.2f}")
    print(f"Strongest Subject: {highest_subject}")
    print(f"Lowest Mark      : {lowest_mark:.2f}")
    print(f"Weakest Subject  : {lowest_subject}")

    # Academic recommendation
    print("\nACADEMIC RECOMMENDATION")
    print("-" * 65)

    if student["status"] == "FAIL":
        print("Focus on improving the failed subjects.")

    elif student["average"] >= 75:
        print("Excellent performance! Keep up the good work.")

    elif student["average"] >= 65:
        print("Very good performance. Aim for higher marks.")

    elif student["average"] >= 55:
        print("Good performance. Continue practising.")

    else:
        print("More revision and regular practice are recommended.")

    print("=" * 65)
    print("             END OF PERFORMANCE REPORT")
    print("=" * 65)


# Display main menu
def display_menu():

    print("\n" + "=" * 65)
    print("                         MAIN MENU")
    print("=" * 65)

    print("1. Add Student")
    print("2. View All Student Reports")
    print("3. View Class Performance")
    print("4. Search Student")
    print("5. Exit")

    print("=" * 65)


# Add a new student
def add_student():

    print("\nADD NEW STUDENT")
    print("-" * 50)

    student = get_student_details()

    student = calculate_results(student)

    students.append(student)
    save_students()

    print("\nStudent added successfully!")
    print(f"Student ID: {student['student_id']}")
    print(f"Total registered students: {len(students)}")


# View all student reports
def view_all_students():

    if not students:
        print("\nNo student records available.")
        print("Please add students using option 1.")
        return

    print(f"\nTotal Students: {len(students)}")

    for student in students:
        display_results(student)


# Analyze overall class performance
def view_class_performance():

    if len(students) == 0:
        print("\nNo student records available.")
        print("Please add students using option 1.")
        return

    total_students = len(students)

    total_average = 0
    passed = 0
    failed = 0

    top_student = students[0]
    lowest_student = students[0]

    for student in students:

        total_average += student["average"]

        if student["status"] == "PASS":
            passed += 1
        else:
            failed += 1

        if student["average"] > top_student["average"]:
            top_student = student

        if student["average"] < lowest_student["average"]:
            lowest_student = student

    class_average = total_average / total_students

    pass_rate = (passed / total_students) * 100
    fail_rate = (failed / total_students) * 100

    print("\n" + "=" * 65)
    print("              CLASS PERFORMANCE REPORT")
    print("=" * 65)

    # Class student summary
    print(f"{'Student ID':<12}{'Name':<22}{'Average':<12}{'Status'}")
    print("-" * 65)

    for student in students:

        student_id = student["student_id"]
        name = student["name"].title()
        average = student["average"]
        status = student["status"]

        print(f"{student_id:<12}{name:<22}{average:<12.2f}{status}")

    print("-" * 65)

    # Class statistics
    print("\nCLASS STATISTICS")
    print("-" * 65)

    print(f"Total Students  : {total_students}")
    print(f"Class Average   : {class_average:.2f}%")
    print(f"Passed Students : {passed}")
    print(f"Failed Students : {failed}")
    print(f"Pass Rate       : {pass_rate:.2f}%")
    print(f"Fail Rate       : {fail_rate:.2f}%")

    # Highest performing student
    print("\nTOP PERFORMING STUDENT")
    print("-" * 65)

    print(f"Name    : {top_student['name'].title()}")
    print(f"ID      : {top_student['student_id']}")
    print(f"Average : {top_student['average']:.2f}%")
    print(f"Grade   : {top_student['grade']}")

    # Lowest performing student
    print("\nSTUDENT REQUIRING MOST IMPROVEMENT")
    print("-" * 65)

    print(f"Name    : {lowest_student['name'].title()}")
    print(f"ID      : {lowest_student['student_id']}")
    print(f"Average : {lowest_student['average']:.2f}%")
    print(f"Grade   : {lowest_student['grade']}")

    print("=" * 65)
    print("              END OF CLASS REPORT")
    print("=" * 65)


# Search student by ID
def search_student():

    if not students:
        print("\nNo student records available.")
        return

    student_id = input("Enter student ID: ").strip().upper()

    for student in students:

        if student["student_id"] == student_id:

            print("\nStudent found successfully!")

            display_results(student)

            return

    print("\nStudent not found!")


# Main application
def main():

    display_header()

    while True:

        display_menu()

        choice = input("Enter your choice (1-5): ").strip()

        if choice == "1":
            add_student()

        elif choice == "2":
            view_all_students()

        elif choice == "3":
            view_class_performance()

        elif choice == "4":
            search_student()

        elif choice == "5":

            print("\n" + "=" * 65)
            print("Thank you for using Student Grade Analyzer!")
            print("Goodbye!")
            print("=" * 65)

            break

        else:
            print("\nInvalid choice. Please select 1-5.")


# Run the application
if __name__ == "__main__":
    main()
