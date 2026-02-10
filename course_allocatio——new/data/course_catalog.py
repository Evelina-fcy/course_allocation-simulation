from models.course import Course

COURSES = [
    # Art
    Course("ART101", "2D Art", "art"),
    Course("ART102", "3D Art", "art"),
    Course("ART103", "Music", "art"),

    # History
    Course("HIS101", "World History", "history"),
    Course("HIS102", "US History", "history"),

    # Math & CS
    Course("MATH101", "Calculus I", "math"),
    Course("CS101", "Intro to CS", "math"),

    # Science
    Course("PHY101", "Physics I", "science"),
    Course("BIO101", "Biology", "science"),
    Course("CHEM101", "Chemistry", "science"),

    # Literature
    Course("LIT101", "American Literature", "literature"),
    Course("LIT102", "World Literature", "literature"),

    # Philosophy
    Course("PHI101", "Intro to Philosophy", "philosophy"),

    # Social Science
    Course("ECO101", "Economics", "social_science"),
    Course("PSY101", "Psychology", "social_science"),
]

import random
from data.time_slots import TIME_SLOTS

for course in COURSES:
    course.time_slot = random.choice(TIME_SLOTS)
