from src.logger import logger
import sqlite3

DATABASE = "data/students.db"

def connect_database():

    connection = sqlite3.connect(DATABASE)

    return connection

def create_table():

    connection = connect_database()

    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS students(

            student_id TEXT PRIMARY KEY,

            name TEXT NOT NULL,

            age INTEGER NOT NULL,

            course TEXT NOT NULL

        )
    """)

    connection.commit()

    connection.close()

def insert_student(student):

    try:

        connection = connect_database()

        cursor = connection.cursor()

        cursor.execute(

            """

            INSERT INTO students

            VALUES (?,?,?,?)

            """,

            (

                student.student_id,

                student.name,

                student.age,

                student.course

            )

        )

        connection.commit()

        connection.close()

        logger.info(

            f"Inserted into Database : {student.student_id}"

        )

    except Exception as error:

        logger.error(error)

        print("\nDatabase Error.")


from src.models import Student

def load_students_database():

    connection = connect_database()

    cursor = connection.cursor()

    cursor.execute("""

        SELECT *

        FROM students

    """)

    rows = cursor.fetchall()

    connection.close()

    students = []

    for row in rows:

        students.append(

            Student(

                row[0],

                row[1],

                row[2],

                row[3]

            )

        )

    return students

def search_student_database(student_id):

    connection = connect_database()

    cursor = connection.cursor()

    cursor.execute(
        """
        SELECT *
        FROM students
        WHERE student_id = ?
        """,
        (student_id,)
    )

    row = cursor.fetchone()

    connection.close()

    if row:

        return Student(
            row[0],
            row[1],
            row[2],
            row[3]
        )

    return None

def update_student_database(student):

    connection = connect_database()

    cursor = connection.cursor()

    cursor.execute(
        """
        UPDATE students

        SET
            name = ?,
            age = ?,
            course = ?

        WHERE student_id = ?
        """,
        (
            student.name,
            student.age,
            student.course,
            student.student_id
        )
    )

    connection.commit()

    connection.close()

def delete_student_database(student_id):

    connection = connect_database()

    cursor = connection.cursor()

    cursor.execute(
        """
        DELETE
        FROM students

        WHERE student_id = ?
        """,
        (student_id,)
    )

    connection.commit()

    connection.close()

def display_database_students():

    connection = connect_database()

    cursor = connection.cursor()

    cursor.execute(
        """
        SELECT *
        FROM students
        ORDER BY student_id
        """
    )

    rows = cursor.fetchall()

    connection.close()

    if not rows:

        print("\nNo students found in database.")
        return

    print("\n" + "=" * 70)
    print(f"{'ID':<10}{'NAME':<25}{'AGE':<10}COURSE")
    print("=" * 70)

    for row in rows:

        print(
            f"{row[0]:<10}"
            f"{row[1]:<25}"
            f"{row[2]:<10}"
            f"{row[3]}"
        )

    print("=" * 70)

