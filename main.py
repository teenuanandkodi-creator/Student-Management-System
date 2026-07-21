from src.menu import (
    display_menu,
    get_choice
)
from src.export_import import (
    export_students,
    import_students,
    create_backup
)
from src.storage import load_students
from src.student import (
    add_student,
    view_students,
    search_student,
    update_student,
    delete_student
)

def process_choice(choice, students):

    if choice == "1":

        add_student(students)

    elif choice == "2":

        view_students(students)

    elif choice == "3":

        search_student(students)

    elif choice == "4":

        update_student(students)

    elif choice == "5":

        delete_student(students)

    elif choice == "6":

        export_students(students)

    elif choice == "7":

        students.clear()
        students.extend(import_students())

    elif choice == "8":

        create_backup()

    elif choice == "9":

        print("\nThank you for using Student Management System.")

        return False

    else:

        print("\nInvalid choice.")

    return True

def main():

    students = load_students()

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