import random
from data.course_catalog import COURSES


def schedule_students(students):
    for student in students:
        student.schedule = []
        top_preferences = student.preferences[:5]
        random.shuffle(top_preferences)

        for pref_course in top_preferences:
            if len(student.schedule) >= 2:
                break
            if len(pref_course.enrolled_students) < pref_course.capacity:
                student.schedule.append(pref_course)
                pref_course.enrolled_students.append(student.student_id)

        while len(student.schedule) < 5:
            non_pref_courses = [c for c in COURSES if
                                c not in student.preferences and len(c.enrolled_students) < c.capacity]
            if non_pref_courses:
                rand_course = random.choice(non_pref_courses)
                student.schedule.append(rand_course)
                rand_course.enrolled_students.append(student.student_id)
            else:
                break