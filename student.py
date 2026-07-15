class Student:
    # Class variable (shared)
    total_students = 0

    def __init__(self, roll_no: int, name: str, marks: float):
        self.roll_no = roll_no
        self.name = name
        self.marks = marks
        Student.total_students += 1

    @staticmethod
    def calculate_grade(marks: float) -> str:
        if 90 <= marks <= 100:
            return "A+"
        elif 80 <= marks <= 89:
            return "A"
        elif 70 <= marks <= 79:
            return "B"
        elif 60 <= marks <= 69:
            return "C"
        elif 40 <= marks <= 59:
            return "D"
        else:
            return "Fail"

    @classmethod
    def get_total_students(cls) -> int:
        return cls.total_students

    def update_marks(self, new_marks: float) -> None:
        self.marks = new_marks

    def display(self) -> None:
        grade = Student.calculate_grade(self.marks)
        print("---------------------------------")
        print(f"Roll No : {self.roll_no}")
        print(f"Name    : {self.name}")
        print(f"Marks   : {self.marks}")
        print(f"Grade   : {grade}")
        print("---------------------------------")
