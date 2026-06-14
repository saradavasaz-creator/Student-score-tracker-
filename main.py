# Student Management System

students = []

def add_student():
    name = input("Enter student name: ")
    score = float(input("Enter student score: "))

    students.append({
        "name": name,
        "score": score
    })

    print("Student added successfully!\n")


def show_students():
    if len(students) == 0:
        print("No students found.\n")
        return

    print("\n--- Student List ---")

    for student in students:
        if student["score"] >= 10:
            status = "Passed"
        else:
            status = "Failed"

        print(
            f"Name: {student['name']} | "
            f"Score: {student['score']} | "
            f"Status: {status}"
        )

    print()


def calculate_average():
    if len(students) == 0:
        print("No students available.\n")
        return

    total = 0

    for student in students:
        total += student["score"]

    average = total / len(students)

    print(f"Average Score: {average:.2f}\n")


while True:
    print("===== MENU =====")
    print("1. Add Student")
    print("2. Show Students")
    print("3. Calculate Average")
    print("4. Exit")

    choice = input("Choose an option: ")

    if choice == "1":
        add_student()

    elif choice == "2":
        show_students()

    elif choice == "3":
        calculate_average()

    elif choice == "4":
        print("Goodbye!")
        break

    else:
        print("Invalid choice!\n")
