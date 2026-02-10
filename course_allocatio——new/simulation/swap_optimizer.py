import random
from utils.scoring import preference_score

def swap_optimize(students, iterations=5000):
    for _ in range(iterations):
        low_satisfaction_students = sorted(
            students, key=lambda s: s.satisfaction
        )[:100]

        s1 = random.choice(low_satisfaction_students)
        s2 = random.choice(students)

        if not s1.schedule or not s2.schedule:
            continue

        c1 = random.choice(s1.schedule)
        c2 = random.choice(s2.schedule)

        # 时间冲突检查
        s1_times = {c.time_slot for c in s1.schedule if c != c1}
        s2_times = {c.time_slot for c in s2.schedule if c != c2}

        if c2.time_slot in s1_times or c1.time_slot in s2_times:
            continue

        before = (
            preference_score(c1, s1.preferences)
            + preference_score(c2, s2.preferences)
        )

        after = (
            preference_score(c2, s1.preferences)
            + preference_score(c1, s2.preferences)
        )

        if after > before:
            # 执行交换
            s1.schedule.remove(c1)
            s2.schedule.remove(c2)

            s1.schedule.append(c2)
            s2.schedule.append(c1)
