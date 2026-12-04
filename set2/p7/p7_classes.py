# Full name: Jubelle Kate Pridas
# Section: IV-BSIT C
# Activity code: P7 - Student Management System with Classes
# Date: December 4, 2026


class Student:
    def __init__(self, student_id, name, average):
        self.student_id = student_id
        self.name = name
        self.set_average(average)

    def get_average(self):
        return self.__average

    def set_average(self, average):
        # I-check ang value bago palitan ang private average.
        try:
            value = float(average)
        except (ValueError, TypeError):
            raise ValueError("Average must be a number from 0 to 100.") from None
        if not 0 <= value <= 100:
            raise ValueError("Average must be a number from 0 to 100.")
        self.__average = value

    def update_details(self, name, average):
        self.set_average(average)
        self.name = name

    def display(self):
        print(f"{self.student_id} | {self.name} | Average: {self.get_average():.2f}")


class Course:
    def __init__(self, code, title):
        self.code = code
        self.title = title

    def display(self):
        print(f"Course: {self.code} - {self.title}")


class Enrollment:
    def __init__(self, course, section):
        # Ang Enrollment ang nag-uugnay sa Course at Student objects.
        self.course = course
        self.section = section
        self.students = []

    def add_student(self, student):
        self.students.append(student)

    def display_roster(self):
        self.course.display()
        print(f"Section: {self.section}")
        for student in self.students:
            student.display()
        print(f"Enrolled students: {len(self.students)}")


def main():
    print("P7 - Student Management System with Classes")
    print("Jubelle Kate Pridas | IV-BSIT C")

    course = Course("ELEC4", "Python Programming")
    enrollment = Enrollment(course, "IV-BSIT C")
    students = [
        Student("JKP-001", "Jubelle Kate Pridas", 88),
        Student("JKP-002", "Liza Mendoza", 85),
        Student("JKP-003", "Paolo Garcia", 91),
    ]
    for student in students:
        enrollment.add_student(student)

    print("\nInitial roster:")
    enrollment.display_roster()

    students[0].update_details("Jubelle Kate Pridas", 94)
    print("\nAfter updating Jubelle's average:")
    enrollment.display_roster()

    # Demo na hindi tatanggap ng invalid average ang setter.
    try:
        students[0].set_average(-5)
    except ValueError as error:
        print(f"\nInvalid update rejected: {error}")
    print(f"Jubelle's average is still {students[0].get_average():.2f}.")


if __name__ == "__main__":
    main()

# Sanggunian: Python documentation (classes at private attributes).
# Draft at testing assistance: OpenAI ChatGPT; review at i-run bago isumite.
