import json
from src.models import Student

FILE_NAME = "data/students.json"


def save_students(students):

    data = []

    for student in students:

        data.append(student.to_dict())

    with open(FILE_NAME, "w") as file:

        json.dump(data, file, indent=4)

    print("Students saved successfully.")


def load_students():

    try:

        with open(FILE_NAME, "r") as file:

            data = json.load(file)

            students = []

            for item in data:

                students.append(Student.from_dict(item))

            return students

    except FileNotFoundError:

        return []

    except json.JSONDecodeError:

        print("JSON file is corrupted.")

        return []