from student import Student


def input_roll_no() -> int:
    while True:
        try:
            roll = int(input("Enter Roll Number: ").strip())
            if roll <= 0:
                print("Roll Number must be positive.")
                continue
            return roll
        except ValueError:
            print("Invalid input. Enter an integer roll number.")


def input_name() -> str:
    while True:
        name = input("Enter Name: ").strip()
        if name:
            return name
        print("Name cannot be empty.")


def input_marks() -> float:
    while True:
        try:
            marks = float(input("Enter Marks (0 to 100): ").strip())
            if 0 <= marks <= 100:
                return marks
            print("Marks must be between 0 and 100.")
        except ValueError:
            print("Invalid input. Enter marks as a number.")


def find_student(students: list, roll_no: int):
    # No dictionaries; we search through the list
    for student in students:
        if student.roll_no == roll_no:
            return student
    return None


def add_student(students: list):
    roll_no = input_roll_no()
    if find_student(students, roll_no) is not None:
        print("Roll Number already exists.")
        return

    name = input_name()
    marks = input_marks()

    student = Student(roll_no, name, marks)
    students.append(student)
    print("Student Added Successfully")


def view_all_students(students: list):
    if not students:
        print("No students found.")
        return

    for student in students:
        student.display()


def search_student(students: list):
    roll_no = input_roll_no()
    student = find_student(students, roll_no)

    if student:
        student.display()
    else:
        print("Student Not Found")


def update_marks(students: list):
    roll_no = input_roll_no()
    student = find_student(students, roll_no)

    if not student:
        print("Student Not Found")
        return

    new_marks = input_marks()
    student.update_marks(new_marks)
    print("---- Marks Updated Successfully")


def delete_student(students: list):
    roll_no = input_roll_no()
    student = find_student(students, roll_no)

    if not student:
        print("Student Not Found")
        return

    students.remove(student)
    print("Student Deleted Successfully")


def show_topper(students: list):
    if not students:
        print("No students found.")
        return

    topper = students[0]
    for s in students[1:]:
        if s.marks > topper.marks:
            topper = s

    print("Topper Details:")
    topper.display()


def show_menu():
    print("\n==============================")
    print("Student Management System")
    print("==============================")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Update Marks")
    print("5. Delete Student")
    print("6. Show Topper")
    print("7. Exit")


def main():
    students = []

    while True:
        show_menu()
        choice = input("Enter your choice: ").strip()

        if choice == "1":
            add_student(students)
        elif choice == "2":
            view_all_students(students)
        elif choice == "3":
            search_student(students)
        elif choice == "4":
            update_marks(students)
        elif choice == "5":
            delete_student(students)
        elif choice == "6":
            show_topper(students)
        elif choice == "7":
            print("Exiting...")
            break
        else:
            print("Invalid choice. Please enter 1-7.")


if __name__ == "__main__":
    main()
