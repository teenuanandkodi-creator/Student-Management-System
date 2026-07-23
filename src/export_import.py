import csv
import json
import shutil
from datetime import datetime

from src.models import Student
from src.logger import logger

JSON_FILE = "data/students.json"
CSV_FILE = "data/students.csv"


def export_students(students):

    if not students:
        print("\nNo students available.")
        return

    with open(CSV_FILE, "w", newline="", encoding="utf-8") as file:

        writer = csv.writer(file)

        writer.writerow(
            [
                "Student ID",
                "Name",
                "Age",
                "Course"
            ]
        )

        for student in students:

            writer.writerow(
                [
                    student.student_id,
                    student.name,
                    student.age,
                    student.course
                ]
            )

    print("\nStudents exported successfully.")
    logger.info(

    "Students exported to CSV"

)


def import_students():

    students = []

    try:

        with open(CSV_FILE, "r", encoding="utf-8") as file:

            reader = csv.DictReader(file)

            for row in reader:

                students.append(
                    Student(
                        row["Student ID"],
                        row["Name"],
                        int(row["Age"]),
                        row["Course"]
                    )
                )

        with open(JSON_FILE, "w", encoding="utf-8") as file:

            json.dump(
                [student.to_dict() for student in students],
                file,
                indent=4
            )

        print("\nStudents imported successfully.")
        logger.info(

    "Students imported from CSV"

)
        return students

    except FileNotFoundError:

        print("\nCSV file not found.")

        return []


def create_backup():

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

    backup_file = (
        f"data/backups/students_{timestamp}.json"
    )

    shutil.copy(
        JSON_FILE,
        backup_file
    )

    print("\nBackup created successfully.")
    logger.info(

    "Backup created"

)