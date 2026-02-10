class Student:
    def __init__(
        self,
        student_id,
        major,
        minor,
        year,
        is_stem
    ):
        self.student_id = student_id
        self.major = major
        self.minor = minor
        self.year = year
        self.is_stem = is_stem

        self.general_ed_progress = {}
        self.preferences = []
        self.satisfaction = 0

    def __repr__(self):
        return f"Student {self.student_id} | Major: {self.major}"

