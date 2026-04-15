print("\n--- Practical 12: School Management System ---")

class Student:
    def __init__(self, name, roll_no):
        self.name    = name
        self.roll_no = roll_no

    def show(self):
        print("  Student:", self.name, "| Roll No:", self.roll_no)


class Teacher:
    def __init__(self, name, subject):
        self.name    = name
        self.subject = subject

    def show(self):
        print("  Teacher:", self.name, "| Subject:", self.subject)


class Course:
    def __init__(self, course_name):
        self.course_name = course_name
        self.students    = []
        self.teacher     = None

    def assign_teacher(self, teacher):
        self.teacher = teacher

    def enroll_student(self, student):
        self.students.append(student)

    def show(self):
        print("Course:", self.course_name)
        if self.teacher:
            print("  Teacher:", self.teacher.name)
        print("  Enrolled Students:")
        i = 0
        while i < len(self.students):
            print("   -", self.students[i].name)
            i = i + 1


# --- Demo ---
s1 = Student("Aarav", 1)
s2 = Student("Priya", 2)
t1 = Teacher("Mr. Mehta", "Python")
c1 = Course("Python Programming")
c1.assign_teacher(t1)
c1.enroll_student(s1)
c1.enroll_student(s2)
c1.show()

