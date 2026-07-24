import unittest

from src.models import Student


class TestStudent(unittest.TestCase):

    def test_create_student(self):

        student = Student(
            "S001",
            "Teenu Anand",
            24,
            "Artificial Intelligence"
        )

        self.assertEqual(student.student_id, "S001")
        self.assertEqual(student.name, "Teenu Anand")
        self.assertEqual(student.age, 24)
        self.assertEqual(student.course, "Artificial Intelligence")


if __name__ == "__main__":
    unittest.main()