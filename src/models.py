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
            f"{self.student_id:<10}"
            f"{self.name:<25}"
            f"{self.age:<10}"
            f"{self.course}"
        )