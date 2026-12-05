# Full Name: Jasmine De Leon Santos
# Section: IV-BSIT-B
# Activity: P7 - Student Management System with Classes
# Date: December 5, 2026


def main():
    subject = Subject("Python Programming")
    section = Section("IV-BSIT-B", subject)

    student1 = Student("Tanjiro Kamado", "2024-001", 92)
    student2 = Student("Nezuko Kamado", "2024-002", 89)
    student3 = Student("Zenitsu Agatsuma", "2024-003", 78)

    section.add_student(student1)
    section.add_student(student2)
    section.add_student(student3)

    print("\n_________Before the update_________")
    section.list_students()

    print("\nUpdating Zenitsu's information....")
    student3.update_info("Zenitsu Agatsuma", 85)

    print("\n----Trying an invalid grade----")
    student1.set_grade(150)

    print("\n_________After the update_________")
    section.list_students()


class Student:
    def __init__(self, name, student_id, grade):
        self.name = name                # attributes set through __init__
        self.student_id = student_id
        self.__grade = grade            # private attribute: use the methods below to read or change it

    def get_grade(self):                # method to read the private grade
        return self.__grade

    def set_grade(self, new_grade):     # method to change the private grade
        if new_grade >= 0 and new_grade <= 100:
            self.__grade = new_grade
        else:
            print(f">> Invalid {new_grade} grade for {self.name} (It must be from 0 to 100).")

    def update_info(self, new_name, new_grade):     # method to update the student's information
        self.name = new_name
        self.set_grade(new_grade)

    def display_info(self):             # method to display the student's information
        print(f"ID: {self.student_id} | Name: {self.name} | Grade: {self.get_grade()}")


class Subject:
    def __init__(self, subject_name):
        self.subject_name = subject_name

    def display_info(self):
        print(f"Subject: {self.subject_name}")


class Section:
    def __init__(self, section_name, subject):
        self.section_name = section_name
        self.subject = subject          # a Section has a Subject object
        self.students = []              # a Section holds many Student objects

    def add_student(self, student):
        self.students.append(student)

    def list_students(self):            # shows how the classes work together
        print(f"\n=============== SECTION {self.section_name} ===============")
        self.subject.display_info()
        print("Students:")
        for student in self.students:
            student.display_info()


main()