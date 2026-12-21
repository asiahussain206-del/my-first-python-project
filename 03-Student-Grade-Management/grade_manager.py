
# PROJECT 3: STUDENT GRADE MANAGEMENT SYSTEM

students = []

# Function to calculate grade
def calculate_grade(percentage):

    if percentage >= 90:
        return "A+"
    elif percentage >= 80:
        return "A"
    elif percentage >= 70:
        return "B"
    elif percentage >= 60:
        return "C"
    elif percentage >= 50:
        return "D"
    else:
        return "F"


# Function to add student
def add_student():

    name = input("Enter student name: ")
    student_id = input("Enter student ID: ")

    subjects = ["Python", "Database", "Networking"]
    marks = []

    for subject in subjects:

        while True:
            try:
                mark = float(input(f"Enter {subject} marks (out of 100): "))

                if 0 <= mark <= 100:
                    marks.append(mark)
                    break
                else:
                    print("Marks must be between 0 and 100.")

            except ValueError:
                print("Please enter a valid number.")

    total = sum(marks)
    percentage = total / len(subjects)
    grade = calculate_grade(percentage)

    status = "PASS" if percentage >= 50 else "FAIL"

    student = {
        "name": name,
        "id": student_id,
        "marks": marks,
        "total": total,
        "percentage": percentage,
        "grade": grade,
        "status": status
    }

    students.append(student)

    print("\nStudent added successfully!")


# Function to display students
def display_students():

    if not students:
        print("No student records found.")
        return

    for student in students:

        print("\n----- STUDENT RESULT -----")
        print("Name:", student["name"])
        print("ID:", student["id"])
        print("Marks:", student["marks"])
        print("Total:", student["total"], "/ 300")
        print("Percentage:", student["percentage"], "%")
        print("Grade:", student["grade"])
        print("Status:", student["status"])


# Main menu
def main():

    while True:

        print("\n===== STUDENT GRADE MANAGEMENT =====")
        print("1. Add Student")
        print("2. Display Students")
        print("3. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_student()

        elif choice == "2":
            display_students()

        elif choice == "3":
            print("Thank you for using the system!")
            break

        else:
            print("Invalid choice. Try again.")


main()
