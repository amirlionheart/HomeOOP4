class Student:
    def __init__(self, name, surname, gender):
        self.name = name
        self.surname = surname
        self.gender = gender
        self.finished_courses = []
        self.courses_in_progress = []
        self.grades = {}

    def rate_lecturer(self, lecturer_obj, course, grade):
        if (isinstance(lecturer_obj, Lecturer) and
                course in self.courses_in_progress and
                course in lecturer_obj.courses_attached and
                1 <= grade <= 10):

            if course in lecturer_obj.grades:
                lecturer_obj.grades[course] += [grade]
            else:
                lecturer_obj.grades[course] = [grade]
            return None
        else:
            return 'Ошибка'

    def get_average_grade(self):
        if not self.grades:
            return 0
        all_grades = []
        for course_grades in self.grades.values():
            all_grades.extend(course_grades)
        return sum(all_grades) / len(all_grades)

    def get_average_grade_by_course(self, course):
        if course in self.grades and self.grades[course]:
            return sum(self.grades[course]) / len(self.grades[course])
        return 0

    def __str__(self):
        courses_in_progress_str = ', '.join(self.courses_in_progress)
        finished_courses_str = ', '.join(self.finished_courses) if self.finished_courses else "Нет завершенных курсов"
        return (f"Имя: {self.name}\n"
                f"Фамилия: {self.surname}\n"
                f"Средняя оценка за домашние задания: {self.get_average_grade():.1f}\n"
                f"Курсы в процессе изучения: {courses_in_progress_str}\n"
                f"Завершенные курсы: {finished_courses_str}")

    def __eq__(self, other):
        if not isinstance(other, Student):
            return NotImplemented
        return self.get_average_grade() == other.get_average_grade()

    def __lt__(self, other):
        if not isinstance(other, Student):
            return NotImplemented
        return self.get_average_grade() < other.get_average_grade()

    def __le__(self, other):
        if not isinstance(other, Student):
            return NotImplemented
        return self.get_average_grade() <= other.get_average_grade()


class Mentor:
    def __init__(self, name, surname):
        self.name = name
        self.surname = surname
        self.courses_attached = []


class Reviewer(Mentor):
    def rate_hw(self, student_obj, course, grade):
        if (isinstance(student_obj, Student) and
                course in self.courses_attached and
                course in student_obj.courses_in_progress and
                1 <= grade <= 10):

            if course in student_obj.grades:
                student_obj.grades[course] += [grade]
            else:
                student_obj.grades[course] = [grade]
            return None
        else:
            return 'Ошибка'

    def __str__(self):
        return (f"Имя: {self.name}\n"
                f"Фамилия: {self.surname}")


class Lecturer(Mentor):
    def __init__(self, name, surname):
        super().__init__(name, surname)
        self.grades = {}

    def get_average_grade(self):
        if not self.grades:
            return 0
        all_grades = []
        for course_grades in self.grades.values():
            all_grades.extend(course_grades)
        return sum(all_grades) / len(all_grades)

    def get_average_grade_by_course(self, course):
        if course in self.grades and self.grades[course]:
            return sum(self.grades[course]) / len(self.grades[course])
        return 0

    def __str__(self):
        return (f"Имя: {self.name}\n"
                f"Фамилия: {self.surname}\n"
                f"Средняя оценка за лекции: {self.get_average_grade():.1f}")

    def __eq__(self, other):
        if not isinstance(other, Lecturer):
            return NotImplemented
        return self.get_average_grade() == other.get_average_grade()

    def __lt__(self, other):
        if not isinstance(other, Lecturer):
            return NotImplemented
        return self.get_average_grade() < other.get_average_grade()

    def __le__(self, other):
        if not isinstance(other, Lecturer):
            return NotImplemented
        return self.get_average_grade() <= other.get_average_grade()


def calculate_average_hw_grade(students_list, course):
    total_grade = 0
    count = 0

    for student in students_list:
        if course in student.grades:
            total_grade += sum(student.grades[course])
            count += len(student.grades[course])

    if count == 0:
        return 0
    return total_grade / count


def calculate_average_lecture_grade(lecturers_list, course):
    total_grade = 0
    count = 0

    for lecturer in lecturers_list:
        if course in lecturer.grades:
            total_grade += sum(lecturer.grades[course])
            count += len(lecturer.grades[course])

    if count == 0:
        return 0
    return total_grade / count


lecturer1 = Lecturer('Иван', 'Иванов')
lecturer2 = Lecturer('Петр', 'Петров')

reviewer1 = Reviewer('Сергей', 'Сергеев')
reviewer2 = Reviewer('Анна', 'Андреева')

student1 = Student('Ольга', 'Алёхина', 'Ж')
student2 = Student('Алексей', 'Кузнецов', 'М')

lecturer1.courses_attached += ['Python', 'Git']
lecturer2.courses_attached += ['Python', 'Java']

reviewer1.courses_attached += ['Python', 'Git']
reviewer2.courses_attached += ['Python', 'Java']

student1.courses_in_progress += ['Python', 'Git']
student1.finished_courses += ['Введение в программирование']
student2.courses_in_progress += ['Python', 'Java']
student2.finished_courses += ['Git']

student1.rate_lecturer(lecturer1, 'Python', 9)
student1.rate_lecturer(lecturer1, 'Python', 8)
student1.rate_lecturer(lecturer1, 'Git', 7)
student2.rate_lecturer(lecturer2, 'Python', 10)
student2.rate_lecturer(lecturer2, 'Java', 9)

reviewer1.rate_hw(student1, 'Python', 8)
reviewer1.rate_hw(student1, 'Python', 9)
reviewer1.rate_hw(student1, 'Git', 7)
reviewer2.rate_hw(student2, 'Python', 10)
reviewer2.rate_hw(student2, 'Java', 9)

print(reviewer1)
print()
print(reviewer2)
print()
print(lecturer1)
print()
print(lecturer2)
print()
print(student1)
print()
print(student2)
print()

print(f"lecturer1 > lecturer2: {lecturer1 > lecturer2}")
print(f"lecturer1 == lecturer2: {lecturer1 == lecturer2}")
print(f"student1 < student2: {student1 < student2}")
print(f"student1 == student2: {student1 == student2}")

students = [student1, student2]
lecturers = [lecturer1, lecturer2]

python_avg_hw = calculate_average_hw_grade(students, 'Python')
python_avg_lecture = calculate_average_lecture_grade(lecturers, 'Python')
git_avg_hw = calculate_average_hw_grade(students, 'Git')
java_avg_hw = calculate_average_hw_grade(students, 'Java')

print(f"Средняя оценка за ДЗ по Python: {python_avg_hw:.1f}")
print(f"Средняя оценка за лекции по Python: {python_avg_lecture:.1f}")
print(f"Средняя оценка за ДЗ по Git: {git_avg_hw:.1f}")
print(f"Средняя оценка за ДЗ по Java: {java_avg_hw:.1f}")

print(f"Средняя оценка студента1 по Python: {student1.get_average_grade_by_course('Python'):.1f}")
print(f"Средняя оценка лектора1 по Python: {lecturer1.get_average_grade_by_course('Python'):.1f}")

error1 = student1.rate_lecturer(lecturer1, 'Java', 8)
error2 = reviewer1.rate_hw(student1, 'Java', 8)
print(f"Ошибка при оценке лектора: {error1}")
print(f"Ошибка при оценке ДЗ: {error2}")