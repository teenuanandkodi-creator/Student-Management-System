from src.menu import (
    display_menu,
    get_choice
)

from src.student import (
    add_student,
    view_students
)


def process_choice(choice, students):

    if choice == "1":

        add_student(students)

    elif choice == "2":

        view_students(students)

    elif choice == "3":

        print("\nThank you for using Student Management System.")

        return False

    else:

        print("\nInvalid choice.")

    return True


def main():

    students = []

    running = True

    while running:

        display_menu()

        choice = get_choice()

        running = process_choice(
            choice,
            students
        )


if __name__ == "__main__":
    main()