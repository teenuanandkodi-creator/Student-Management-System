import unittest

from src.models import Student


class TestReport(unittest.TestCase):

    def test_average_age(self):

        students = [

            Student(
                "S001",
                "A",
                20,
                "AI"
            ),

            Student(
                "S002",
                "B",
                30,
                "CS"
            )

        ]

        average = sum(student.age for student in students) / len(students)

        self.assertEqual(average, 25)


if __name__ == "__main__":
    unittest.main()