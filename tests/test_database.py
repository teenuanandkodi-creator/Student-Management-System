import unittest

from src.models import Student


class TestDatabase(unittest.TestCase):

    def test_student_dictionary(self):

        student = Student(
            "S001",
            "Teenu",
            24,
            "AI"
        )

        data = student.to_dict()

        self.assertEqual(data["student_id"], "S001")
        self.assertEqual(data["name"], "Teenu")
        self.assertEqual(data["age"], 24)
        self.assertEqual(data["course"], "AI")


if __name__ == "__main__":
    unittest.main()