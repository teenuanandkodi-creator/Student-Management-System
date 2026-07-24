from src.models import Student
from src.storage import save_students
from src.database import insert_student
from src.database import (
    insert_student,
    update_student_database,
    delete_student_database
)
from src.logger import logger

def add_student(students):

    print("\nADD NEW STUDENT")

    student_id = input("Student ID : ").strip()

    for student in students:
        if student.student_id == student_id:
            print("\nStudent ID already exists.")
            return

    while True:

        name = input("Student Name : ").strip()

        if len(name) < 2:

            print("Name should contain at least 2 characters.")

        else:

         break

    while True:
        try:
            age = int(input("Age : "))
            if age <= 0:
                print("Age must be greater than zero.")
                continue
            break
        except ValueError:
            print("Please enter a valid age.")

    while True:

        course = input("Course : ").strip()

        if len(course) == 0:

            print("Course cannot be empty.")

        else:

            break

    student = Student(
        student_id,
        name,
        age,
        course
    )

    students.append(student)
    logger.info(

    f"Student Added : {student.student_id}"

)
    insert_student(student)
    save_students(students)
    print("\nStudent added successfully!")

def view_students(students):

    if not students:
        print("\nNo students available.")
        return

    print("\n" + "=" * 70)
    print(f"{'ID':<10}{'NAME':<25}{'AGE':<10}COURSE")
    print("=" * 70)

    for student in students:
        student.display()

    print("=" * 70)

def search_student(students):

    student_id = input("\nEnter Student ID : ").strip()

    for student in students:

        if student.student_id == student_id:

            print("\nStudent Found\n")

            print(f"ID      : {student.student_id}")
            print(f"Name    : {student.name}")
            print(f"Age     : {student.age}")
            print(f"Course  : {student.course}")

            return

    print("\nStudent not found.")

def update_student(students):

    student_id = input("\nEnter Student ID to update : ").strip()

    for student in students:

        if student.student_id == student_id:

            print("\nLeave blank to keep existing value.\n")

            new_name = input(f"Name ({student.name}) : ").strip()

            if new_name:
                student.name = new_name

            new_age = input(f"Age ({student.age}) : ").strip()

            if new_age:

                try:
                    age = int(new_age)

                    if age > 0:
                        student.age = age
                    else:
                        print("Invalid age. Keeping existing age.")

                except ValueError:
                    print("Invalid age. Keeping existing age.")

            new_course = input(f"Course ({student.course}) : ").strip()

            if new_course:
                student.course = new_course
            save_students(students)
            update_student_database(student)
            logger.info(

    f"Student Updated : {student.student_id}"

)
            print("\nStudent updated successfully.")

            return

    print("\nStudent not found.")

def delete_student(students):

    student_id = input("\nEnter Student ID to delete : ").strip()

    for student in students:

        if student.student_id == student_id:

            students.remove(student)
            save_students(students)
            delete_student_database(student_id)
            logger.info(

    f"Student Deleted : {student_id}"

)
            print("\nStudent deleted successfully.")

            return

    print("\nStudent not found.")