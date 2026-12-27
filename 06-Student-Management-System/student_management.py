

import json
import os

FILE_NAME = "students.json"


# Load student records
def load_students():
    if os.path.exists(FILE_NAME):
        try:
            with open(FILE_NAME, "r") as file:
                return json.load(file)
        except (json.JSONDecodeError, OSError):
            print("Error reading student data.")
            return []

    return []


# Save student records
def save_students():
    try:
        with open(FILE_NAME, "w") as file:
            json.dump(students, file, indent=4)
    except OSError:
        print("Error saving student records!")


students = load_students()


# Validate required text
def get_valid_text(message):
    while True:
        value = input(message).strip()

        if value:
            return value

        print("Input cannot be empty. Try again.")


# Validate age
def get_valid_age():
    while True:
        age = input("Enter Student Age: ").strip()

        try:
            age = int(age)

            if age > 0:
                return age

            print("Age must be greater than zero.")

        except ValueError:
            print("Please enter a valid number.")


# Display menu
def show_menu():
    print("\n===== STUDENT MANAGEMENT SYSTEM =====")
    print("1. Add Student")
    print("2. View All Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Exit")


# Add student
def add_student():
    print("\n===== ADD STUDENT =====")

    student_id = get_valid_text("Enter Student ID: ")

    for student in students:
        if student["id"] == student_id:
            print("Student ID already exists!")
            return

    name = get_valid_text("Enter Student Name: ")
    age = get_valid_age()
    course = get_valid_text("Enter Student Course: ")

    student = {
        "id": student_id,
        "name": name,
        "age": age,
        "course": course
    }

    students.append(student)
    save_students()

    print("Student added successfully!")


# View students
def view_students():
    print("\n===== STUDENT RECORDS =====")

    if not students:
        print("No students found.")
        return

    for student in students:
        print("------------------------")
        print("ID:", student["id"])
        print("Name:", student["name"])
        print("Age:", student["age"])
        print("Course:", student["course"])


# Search student
def search_student():
    student_id = get_valid_text("Enter Student ID to search: ")

    for student in students:
        if student["id"] == student_id:
            print("\nStudent Found!")
            print("ID:", student["id"])
            print("Name:", student["name"])
            print("Age:", student["age"])
            print("Course:", student["course"])
            return

    print("Student not found.")


# Update student
def update_student():
    student_id = get_valid_text("Enter Student ID to update: ")

    for student in students:
        if student["id"] == student_id:

            print("Leave a field empty to keep its current value.")

            name = input("New Name: ").strip()
            age = input("New Age: ").strip()
            course = input("New Course: ").strip()

            if name:
                student["name"] = name

            if age:
                try:
                    new_age = int(age)

                    if new_age <= 0:
                        print("Age must be positive. Update cancelled.")
                        return

                    student["age"] = new_age

                except ValueError:
                    print("Invalid age. Update cancelled.")
                    return

            if course:
                student["course"] = course

            save_students()
            print("Student updated successfully!")
            return

    print("Student not found.")


# Delete student
def delete_student():
    student_id = get_valid_text("Enter Student ID to delete: ")

    for student in students:
        if student["id"] == student_id:

            confirmation = input(
                "Are you sure you want to delete? (yes/no): "
            ).strip().lower()

            if confirmation == "yes":
                students.remove(student)
                save_students()
                print("Student deleted successfully!")

            else:
                print("Deletion cancelled.")

            return

    print("Student not found.")


# Main program
def main():
    while True:
        show_menu()

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            add_student()

        elif choice == "2":
            view_students()

        elif choice == "3":
            search_student()

        elif choice == "4":
            update_student()

        elif choice == "5":
            delete_student()

        elif choice == "6":
            print("Thank you for using Student Management System!")
            break

        else:
            print("Invalid choice. Enter 1 to 6.")


if __name__ == "__main__":
    main()
