from collections import Counter


def show_statistics(students):

    print("\n" + "=" * 55)
    print("            STUDENT STATISTICS")
    print("=" * 55)

    if not students:
        print("No student records found.")
        print("=" * 55)
        return

    print(f"Total Students : {len(students)}")

    average_age = sum(student.age for student in students) / len(students)

    print(f"Average Age    : {average_age:.2f}")

    print("=" * 55)

def course_report(students):

    print("\n" + "=" * 55)
    print("          COURSE WISE REPORT")
    print("=" * 55)

    if not students:
        print("No student records found.")
        return

    courses = Counter()

    for student in students:

        courses[student.course] += 1

    print(f"{'Course':<35}{'Students'}")
    print("-" * 55)

    for course, count in courses.items():

        print(f"{course:<35}{count}")

    print("=" * 55)

