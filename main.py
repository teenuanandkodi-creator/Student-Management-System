from src.models import Student


def main():

    student1 = Student(
        "S001",
        "Teenu Anand",
        24,
        "Artificial Intelligence"
    )
    student2 = Student(
    "S002",
    "Anand kodi",
    22,
    "Computer Science"
    )
    student3 = Student(
    "S003",
    "Kodi",
    23,
    "Computer Science"
    )

    print("\nStudent Details\n")

    print(f"{'ID':<8}{'Name':<20}{'Age':<8}Course")

    print("-" * 60)

    student1.display()
    student2.display()
    student3.display()


if __name__ == "__main__":
    main()