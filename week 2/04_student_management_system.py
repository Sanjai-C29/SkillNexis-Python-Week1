# STUDENT MANAGEMENT SYSTEM USING CSV

import csv
import os

FILE_NAME = "students.csv"


# Create CSV file if it does not exist
def initialize_file():
    if not os.path.exists(FILE_NAME):
        with open(FILE_NAME, "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["Roll Number", "Name", "Marks"])


# Add a new student
def add_student():
    print("\n========== ADD STUDENT ==========")

    roll = input("Enter Roll Number: ").strip()
    name = input("Enter Student Name: ").strip()

    try:
        marks = float(input("Enter Marks: "))

        if not roll or not name:
            print("Roll number and name cannot be empty!")
            return

        if marks < 0 or marks > 100:
            print("Marks must be between 0 and 100!")
            return

        students = read_students()

        for student in students:
            if student["Roll Number"] == roll:
                print("Student with this roll number already exists!")
                return

        with open(FILE_NAME, "a", newline="") as file:
            writer = csv.writer(file)
            writer.writerow([roll, name, marks])

        print("Student added successfully!")

    except ValueError:
        print("Invalid marks! Please enter a number.")


# Read all student records
def read_students():
    with open(FILE_NAME, "r", newline="") as file:
        reader = csv.DictReader(file)
        return list(reader)


# Search for a student
def search_student():
    print("\n========== SEARCH STUDENT ==========")

    roll = input("Enter Roll Number to search: ").strip()
    students = read_students()

    for student in students:
        if student["Roll Number"] == roll:
            print("\nStudent Record Found!")
            print("Roll Number:", student["Roll Number"])
            print("Name       :", student["Name"])
            print("Marks      :", student["Marks"])
            return

    print("Student record not found!")


# Delete a student
def delete_student():
    print("\n========== DELETE STUDENT ==========")

    roll = input("Enter Roll Number to delete: ").strip()
    students = read_students()

    updated_students = [
        student for student in students
        if student["Roll Number"] != roll
    ]

    if len(updated_students) == len(students):
        print("Student record not found!")
        return

    with open(FILE_NAME, "w", newline="") as file:
        fieldnames = ["Roll Number", "Name", "Marks"]
        writer = csv.DictWriter(file, fieldnames=fieldnames)

        writer.writeheader()
        writer.writerows(updated_students)

    print("Student record deleted successfully!")


# Display all students
def display_students():
    print("\n========== ALL STUDENT RECORDS ==========")

    students = read_students()

    if not students:
        print("No student records available!")
        return

    for student in students:
        print("-----------------------------------")
        print("Roll Number:", student["Roll Number"])
        print("Name       :", student["Name"])
        print("Marks      :", student["Marks"])

    print("-----------------------------------")


# Main menu
def student_management_system():

    initialize_file()

    while True:
        print("\n====== STUDENT MANAGEMENT SYSTEM ======")
        print("1. Add Student")
        print("2. Search Student")
        print("3. Delete Student")
        print("4. Display All Students")
        print("5. Exit")

        choice = input("\nEnter your choice (1-5): ").strip()

        if choice == "1":
            add_student()

        elif choice == "2":
            search_student()

        elif choice == "3":
            delete_student()

        elif choice == "4":
            display_students()

        elif choice == "5":
            print("\nThank you for using Student Management System!")
            break

        else:
            print("Invalid choice! Please select 1 to 5.")


# Run the application
student_management_system()