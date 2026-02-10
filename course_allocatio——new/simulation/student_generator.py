import random
from models.student import Student
from config.settings import NUM_STUDENTS

MAJORS = ["CS", "Math", "Physics", "History", "Philosophy", "Economics", "Art", "Music",  "Sociology","Political","Chemistry", "Biology"]
MINORS = [None, "CS", "Math", "Physics", "History", "Philosophy", "Economics", "Art", "Music",  "Sociology","Political","Chemistry", "Biology"]

def generate_students():
    students = []

    for i in range(NUM_STUDENTS):
        major = random.choice(MAJORS)
        minor = random.choice(MINORS)
        year = random.randint(1, 4)
        is_stem = major in ["CS", "Math", "Physics"]

        student = Student(
            student_id=i,
            major=major,
            minor=minor,
            year=year,
            is_stem=is_stem
        )
        students.append(student)

    return students

