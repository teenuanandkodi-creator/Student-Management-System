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

    connection = connect_database()

    cursor = connection.cursor()

    cursor.execute("""

        INSERT INTO students

        VALUES (?,?,?,?)

    """,(

        student.student_id,

        student.name,

        student.age,

        student.course

    ))

    connection.commit()

    connection.close()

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