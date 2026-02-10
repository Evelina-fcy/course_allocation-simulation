from utils.scoring import preference_score

def evaluate_system(students):
    total = 0
    for student in students:
        score = 0
        for course in getattr(student, "schedule", []):
            score += preference_score(course, student.preferences)
        student.satisfaction = score
        total += score
    return total
