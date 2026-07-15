from src.models import Student


def add_student(students):

    print("\nADD NEW STUDENT")

    student_id = input("Student ID : ")
    name = input("Student Name : ")

    while True:

        try:
            age = int(input("Age : "))

            if age <= 0:
                print("Age must be greater than zero.")
                continue

            break

        except ValueError:
            print("Please enter a valid age.")

    course = input("Course : ")

    student = Student(
        student_id,
        name,
        age,
        course
    )

    students.append(student)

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