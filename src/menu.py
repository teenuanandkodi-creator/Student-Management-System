def display_menu():

    print("\n" + "=" * 55)
    print("        STUDENT MANAGEMENT SYSTEM")
    print("=" * 55)

    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Export CSV")
    print("7. Import CSV")
    print("8. Backup Data")
    print("9. Student Statistics")
    print("10. Course Report")
    print("11. Sort by Name")
    print("12. Sort by Age")
    print("13. Exit")

    print("=" * 55)


def get_choice():

    return input("Enter your choice (1-13): ")