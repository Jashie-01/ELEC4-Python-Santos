# Full Name: Jasmine De Leon Santos
# Section: IV-BSIT-B
# Activity: P8 - Inheritance and Polymorphism
# Date: December 6, 2026


def main():
    person = Person("Kagaya Ubuyashiki", 23)
    student1 = Student("Tanjiro Kamado", 15, "BSIT")
    student2 = Student("Nezuko Kamado", 14, "BSIT")
    teacher = Teacher("Sakonji Urokodaki", 60, "Python Programming")

    people = [person, student1, student2, teacher]      # objects of different classes in one list

    print("\n===== THEIR INTRODUCTIONS =====\n")
    for member in people:
        member.introduce()                              # same method name, different output


class Person:                       # parent class
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def introduce(self):
        print(f"Hi, I'm {self.name} and I'm {self.age} years old.\n")


class Student(Person):                  # child class: inherits from Person
    def __init__(self, name, age, course):
        super().__init__(name, age)     # reuse the parent's __init__ for name and age
        self.course = course            # the Student's own attribute

    def introduce(self):                # overrides the parent's introduce()
        print(f"Hi, I'm {self.name}, {self.age} years old and I'm a student taking {self.course}.\n")


class Teacher(Person):                  # child class: inherits from Person
    def __init__(self, name, age, subject):
        super().__init__(name, age)     # reuse the parent's __init__ for name and age
        self.subject = subject          # the Teacher's own attribute

    def introduce(self):                # overrides the parent's introduce()
        print(f"Hello, I'm {self.name}, {self.age} years old and I teach {self.subject}.\n")


main()


# The meaning of inheritance is that a child class will acquire the properties and behaviors of a parent class. 
# In my code, Student and Teacher classes will inherit properties and behaviors from the Person class through the use of super().__init__(). 
# The meaning of polymorphism is that the same method will produce different results depending on the objects. 
# I added a Person, two Students, and a Teacher into a list and call their introduce() method.