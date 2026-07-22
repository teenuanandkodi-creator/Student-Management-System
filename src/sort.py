def sort_by_name(students):

    students.sort(
        key=lambda student: student.name.lower()
    )

    print("\nStudents sorted by name.")

def sort_by_age(students):

    students.sort(
        key=lambda student: student.age
    )

    print("\nStudents sorted by age.")