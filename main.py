
def calculate_grade(average):
    if average >= 90:
        return "A+"
    elif average >= 80:
        return "A"
    elif average >= 70:
        return "B"
    elif average >= 60:
        return "C"
    elif average >= 40:
        return "D"
    else:
        return "F"


def get_marks(subject):
    while True:
        try:
            mark = float(input(f"Enter {subject} marks: "))
            if 0 <= mark <= 100:
                return mark
            print("Marks must be between 0 and 100.")
        except ValueError:
            print("Please enter valid marks.")


def analyze_student():
    name = input("Enter student name: ")

    subjects = [
        "Mathematics",
        "English",
        "Science",
        "Computer Science",
        "Physics"
    ]

    marks = {}

    for subject in subjects:
        marks[subject] = get_marks(subject)

    total = sum(marks.values())
    average = total / len(subjects)

    status = "PASS" if all(
        mark >= 40 for mark in marks.values()
    ) else "FAIL"

    grade = calculate_grade(average)
    if status == "FAIL":
        grade = "F"

    print("\n========== PERFORMANCE REPORT ==========")
    print(f"Student Name : {name}")

    for subject, mark in marks.items():
        print(f"{subject:20}: {mark}")

    print("----------------------------------------")
    print(f"Total Marks  : {total}/{len(subjects) * 100}")
    print(f"Average      : {average:.2f}%")
    print(f"Grade        : {grade}")
    print(f"Status       : {status}")
    print("========================================")


while True:
    analyze_student()

    choice = input("\nAnalyze another student? (y/n): ")
    if choice.lower() != "y":
        print("Thank you!")
        break
