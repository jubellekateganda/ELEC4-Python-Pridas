# Full name: Jubelle Kate Pridas
# Section: IV-BSIT C
# Activity code: P8 - Inheritance and Polymorphism
# Date: December 4, 2026


class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def introduce(self):
        return f"Person: {self.name}, age {self.age}."


class Student(Person):
    def __init__(self, name, age, program):
        # Parent constructor ang nagse-set ng common information.
        super().__init__(name, age)
        self.program = program

    def introduce(self):
        return f"Student: {self.name}, age {self.age}, taking {self.program}."


class Teacher(Person):
    def __init__(self, name, age, subject):
        super().__init__(name, age)
        self.subject = subject

    def introduce(self):
        return f"Teacher: {self.name}, age {self.age}, teaching {self.subject}."


def main():
    print("P8 - Inheritance and Polymorphism")
    print("Jubelle Kate Pridas | IV-BSIT C")
    print("\nSample people:")

    # Sample names at ages lang ang nasa demonstration.
    people = [
        Person("Rosa Mendoza", 40),
        Student("Liza Mendoza", 21, "BSIT"),
        Teacher("Paolo Garcia", 32, "Python Programming"),
    ]
    for person in people:
        print(person.introduce())


if __name__ == "__main__":
    main()

# Sanggunian: Python documentation (inheritance at method overriding).
# Draft at testing assistance: OpenAI ChatGPT; review at i-run bago isumite.
# Nagmamana ang Student at Teacher ng name at age mula sa Person.
# Ginagamit nila ang super().__init__() para i-set ang common attributes.
# May sariling attribute at overridden introduce() ang bawat child class.
# Sa iisang list at loop, iba-ibang introduction ang ibinabalik kaya makikita ang polymorphism.
