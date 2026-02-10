class Course:
    def __init__(self, course_id, name, category, capacity=100, time_slot=None):
        self.course_id = course_id
        self.name = name
        self.category = category
        self.capacity = capacity
        self.time_slot = time_slot
        self.enrolled_students = []

    def has_space(self):
        return len(self.enrolled_students) < self.capacity

    def __repr__(self):
        return f"{self.name} ({self.category}, {self.time_slot})"
