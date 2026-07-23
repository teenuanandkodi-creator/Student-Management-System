def display_menu():

    print("\n" + "=" * 60)
    print("        STUDENT MANAGEMENT SYSTEM")
    print("=" * 60)

    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Export CSV")
    print("7. Import CSV")
    print("8. Backup JSON")
    print("9. Statistics")
    print("10. Course Report")
    print("11. Sort by Name")
    print("12. Sort by Age")
    print("13. Load Students from Database")
    print("14. Search Student in Database")
    print("15. View Database Records")
    print("16. Exit")

    print("=" * 60)


def get_choice():

    return input("Enter choice (1-16): ")