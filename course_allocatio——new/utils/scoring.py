def preference_score(course, preference_list):
    if course not in preference_list:
        return 0
    rank = preference_list.index(course)
    return max(0, 10 - rank)
