class Student:
    """
    Represents a student.
    """

    def __init__(self, student_id, name, age, course):

        self.student_id = student_id
        self.name = name
        self.age = age
        self.course = course

    def display(self):

        print(
            f"{self.student_id:<8}"
            f"{self.name:<20}"
            f"{self.age:<8}"
            f"{self.course}"
        )