from simulation.student_generator import generate_students
from simulation.preference_generator import generate_preferences
from data.course_catalog import COURSES
from simulation.scheduler import schedule_students

def main():
    students = generate_students()

    for student in students:
        generate_preferences(student, COURSES)

    # 测试输出
    for s in students[:5]:
        print(s)
        print("Preferences:", s.preferences)
        print("-" * 40)

    for c in COURSES:
        c.enrolled_students = []

    schedule_students(students)

    for s in students[:5]:
        print(s)
        print("Final Schedule:")
        for c in s.schedule:
            print("  ", c)
        print("-" * 40)

    from simulation.evaluator import evaluate_system
    from simulation.swap_optimizer import swap_optimize

    print("Initial satisfaction:", evaluate_system(students))

    swap_optimize(students, iterations=10000)

    print("After swap optimization:", evaluate_system(students))

    from analysis.satisfaction_analysis import analyze_satisfaction
    swap_optimize(students, iterations=10000)
    analyze_satisfaction(students, title="Optimized Satisfaction Distribution")


if __name__ == "__main__":
    main()


