from database import *

while True:

    print("\n===== STUDENT DATABASE MANAGEMENT SYSTEM =====")

    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Exit")

    choice = input("Enter choice: ")


    # Add Student
    if choice == "1":

        name = input("Enter name: ")
        age = int(input("Enter age: "))
        course = input("Enter course: ")
        email = input("Enter email: ")

        add_student(name, age, course, email)


    # View Students
    elif choice == "2":

        view_students()


    # Search Student
    elif choice == "3":

        student_id = int(input("Enter Student ID: "))

        search_student(student_id)


    # Update Student
    elif choice == "4":

        student_id = int(input("Enter Student ID: "))

        name = input("Enter new name: ")
        age = int(input("Enter new age: "))
        course = input("Enter new course: ")
        email = input("Enter new email: ")

        update_student(student_id, name, age, course, email)


    # Delete Student
    elif choice == "5":

        student_id = int(input("Enter Student ID: "))

        delete_student(student_id)


    # Exit
    elif choice == "6":

        print("Thank You!")
        break


    else:
        print("Invalid Choice!")