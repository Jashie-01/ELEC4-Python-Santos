# Full Name: Jasmine De Leon Santos
# Section: IV-BSIT-B
# Activity: P5 - Student Information File System
# Date: December 4, 2026

file_name = "students.txt"


def show_menu():
    print("\n====== STUDENT INFORMATION SYSTEM ======\n")
    print("(A) Add student")
    print("(B) Display all students")
    print("(C) Search student by ID")
    print("(D) Update student")
    print("(X) Exit")


def main():
    records = load_records()
    while True:
        show_menu()
        choice = input("\nWhat would you like to do? (Enter a letter A, B, C, D, or X): ")
        if choice == "A":
            add_student(records)
        elif choice == "B":
            display_students(records)
        elif choice == "C":
            search_student(records)
        elif choice == "D":
            update_student(records)
        elif choice == "X":
            break
        else:
            print("\n>> Invalid input. Please enter (A, B, C, D, or X) only.")


def add_student(records):           # function of adding a student
    student_id = input("\nEnter student ID: ")

    for record in records:
        if record[0] == student_id:
            print("\n>> Notice: That student ID already exists.")
            return

    name = input("Enter full name: ")
    course_section = input("Enter course/section: ")

    try:
        average = float(input("Enter general average: "))
    except ValueError:
        print("\n>> Invalid average. Please enter a number.")
    else:
        records.append([student_id, name, course_section, str(average)])
        save_records(records)                # save the new student to the file right away
        print(f"\n>> {name} was added.")


def display_students(records):                # function of displaying all students
    if len(records) == 0:
        print("\n>> No students yet on the list.")
        return

    print("\n========== STUDENT LIST ==========\n")
    for record in records:
        print(f"ID: {record[0]} | Name: {record[1]} | Course/Section: {record[2]} | Average: {record[3]}")


def search_student(records):                  # function of searching a student by ID
    student_id = input("\nEnter the student ID to search: ")

    for record in records:
        if record[0] == student_id:
            print("\n>> Student found:")
            print(f"ID: {record[0]} | Name: {record[1]} | Course/Section: {record[2]} | Average: {record[3]}")
            return

    print("\n>> Student ID was not found.")


def update_student(records):               # function of updating a student's information
    student_id = input("\nEnter the student ID to update: ")

    for record in records:
        if record[0] == student_id:
            name = input("Enter new full name: ")
            course_section = input("Enter new course/section: ")

            try:
                average = float(input("Enter new general average: "))
            except ValueError:
                print("\n>> Invalid average. Nothing was changed.")
            else:
                record[1] = name                # replace the old values in the list
                record[2] = course_section
                record[3] = str(average)
                save_records(records)
                print("\n>> Student information was updated and saved.")
            return

    print("\n>> Student ID was not found.")


def load_records():          # function of loading the records from the file
    records = []

    try:
        with open(file_name, "r") as file:          # "r" means read
            for line in file:                       # reads the file one line at a time
                line = line.strip()                 # removes the new line at the end# skip empty lines
                if line != "":                              
                    records.append(line.split(","))     # "ID,Name,Section,Avg" becomes a list
    except FileNotFoundError:                   # runs if students.txt does not exist yet
        print(f"\n>> {file_name} was not found yet. Starting with an empty list.")

    return records


def save_records(records):                # function of saving the records to the file
    with open(file_name, "w") as file:      # "w" means write
        for record in records:
            file.write(",".join(record) + "\n")


main()