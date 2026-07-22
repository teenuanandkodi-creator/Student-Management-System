from src.menu import (
    display_menu,
    get_choice
)
from src.database import (
    create_table,
    load_students_database
)
from src.export_import import (
    export_students,
    import_students,
    create_backup
)
from src.report import(
    show_statistics,
    course_report
)
from src.sort import(
    sort_by_age,
    sort_by_name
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
    
            show_statistics(students)

    elif choice == "10":
    
            course_report(students)

    elif choice == "11":
    
            sort_by_name(students)

    elif choice == "12":
    
            sort_by_age(students)

    elif choice == "13":
        
                students.clear()
                students.extend(
                     load_students_database()
                )
                print("\n Students loaded from the database")

    elif choice == "14":

        print("\nThank you for using Student Management System.")

        return False

    else:

        print("\nInvalid choice.")

    return True

def main():

    create_table()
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