
# Day 05 - Student Record Management System

print("=" * 50)
print("       STUDENT RECORD MANAGEMENT SYSTEM")
print("=" * 50)

students = []


def add_student():

    name = input("Enter student name: ").strip()

    if not name:
        print("Name cannot be empty!")
        return

    try:
        marks = float(input("Enter student marks: "))

        if marks < 0 or marks > 100:
            print("Marks must be between 0 and 100!")
            return

    except ValueError:
        print("Invalid marks! Enter a number.")
        return


    student = (name, marks)

    students.append(student)

    print("Student added successfully!")


def view_students():

    if not students:
        print("No student records found!")
        return

    print("\n" + "-" * 50)
    print("              ALL STUDENTS")
    print("-" * 50)

    for index, student in enumerate(students, start=1):

        name, marks = student

        print(f"{index}. Name: {name} | Marks: {marks}")

    print("-" * 50)


def search_student():

    name = input("Enter student name to search: ").strip()

    found = False

    for student in students:

        if student[0].lower() == name.lower():

            print("\nStudent found!")
            print(f"Name  : {student[0]}")
            print(f"Marks : {student[1]}")

            found = True
            break

    if not found:
        print("Student not found!")


def update_student():

    name = input("Enter student name to update: ").strip()

    for index, student in enumerate(students):

        if student[0].lower() == name.lower():

            try:
                new_marks = float(input("Enter new marks: "))

                if new_marks < 0 or new_marks > 100:
                    print("Marks must be between 0 and 100!")
                    return

            except ValueError:
                print("Invalid marks!")
                return

            
            students[index] = (student[0], new_marks)

            print("Student marks updated successfully!")
            return

    print("Student not found!")


def delete_student():

    name = input("Enter student name to delete: ").strip()

    for student in students:

        if student[0].lower() == name.lower():

            students.remove(student)

            print("Student deleted successfully!")
            return

    print("Student not found!")


def class_statistics():

    if not students:
        print("No records available for analysis!")
        return

    total_marks = 0

    for student in students:
        total_marks += student[1]

    average = total_marks / len(students)

    highest_student = max(students, key=lambda student: student[1])

    print("\n" + "=" * 50)
    print("              CLASS STATISTICS")
    print("=" * 50)

    print(f"Total Students : {len(students)}")
    print(f"Total Marks    : {total_marks}")
    print(f"Average Marks  : {average:.2f}")

    print(f"Top Student    : {highest_student[0]}")
    print(f"Highest Marks  : {highest_student[1]}")

    print("=" * 50)


while True:

    print("\nMAIN MENU")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Class Statistics")
    print("7. Exit")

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
        class_statistics()

    elif choice == "7":
        print("\nThank you for using Student Management System!")
        break

    else:
        print("Invalid choice! Please select 1-7.")
