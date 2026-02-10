import random
from config.settings import (
    PREFERENCE_LIST_LENGTH,
    STEM_STUDENT_HUMANITIES_PROB,
    HUMANITIES_STUDENT_STEM_PROB
)

def generate_preferences(student, courses):
    preferences = []

    for course in courses:
        if student.is_stem:
            if course.category in ["math", "science","Chemistry", "Biology"]:
                weight = 0.6
            else:
                weight = STEM_STUDENT_HUMANITIES_PROB
        else:
            if course.category in [
                "art", "history", "literature", "philosophy", "social_science", "Music",  "Sociology","Political"
            ]:
                weight = 0.6
            else:
                weight = HUMANITIES_STUDENT_STEM_PROB

        if random.random() < weight:
            preferences.append(course)

    if len(preferences) < PREFERENCE_LIST_LENGTH:
        remaining = list(set(courses) - set(preferences))
        preferences += random.sample(
            remaining,
            min(len(remaining), PREFERENCE_LIST_LENGTH - len(preferences))
        )

    random.shuffle(preferences)
    student.preferences = preferences[:PREFERENCE_LIST_LENGTH]
