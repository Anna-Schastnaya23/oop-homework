class Student:
    def __init__(self, name, surname, gender):
        self.name = name
        self.surname = surname
        self.gender = gender
        self.finished_courses = []
        self.courses_in_progress = []
        self.grades = {}

    def rate_lecture(self, lecturer, course, grade):
        if isinstance(lecturer, Lecturer) and course in lecturer.courses_attached and course in self.courses_in_progress:
            if course in lecturer.grades:
                lecturer.grades[course] += [grade]
            else:
                lecturer.grades[course] = [grade]
        else:
            return 'Ошибка'

    def get_average_grade(self):
        all_grades = []

        for grades in self.grades.values():
            all_grades += grades

        if len(all_grades) == 0:
            return 0

        return sum(all_grades) / len(all_grades)

    def __str__(self):
        return (
            f'Имя: {self.name}\n'
            f'Фамилия: {self.surname}\n'
            f'Средняя оценка за домашние задания: {self.get_average_grade()}\n'
            f'Курсы в процессе изучения: {", ".join(self.courses_in_progress)}\n'
            f'Завершенные курсы: {", ".join(self.finished_courses)}'
        )

    def __lt__(self, other):
        return self.get_average_grade() < other.get_average_grade()

    def __gt__(self, other):
        return self.get_average_grade() > other.get_average_grade()

    def __eq__(self, other):
        return self.get_average_grade() == other.get_average_grade()


class Mentor:
    def __init__(self, name, surname):
        self.name = name
        self.surname = surname
        self.courses_attached = []

    # def rate_hw(self, student, course, grade):
    #     if isinstance(student, Student) and course in self.courses_attached and course in student.courses_in_progress:
    #         if course in student.grades:
    #             student.grades[course] += [grade]
    #         else:
    #             student.grades[course] = [grade]
    #     else:
    #         return 'Ошибка'

    def __str__(self):
        return (
            f'Имя: {self.name}\n'
            f'Фамилия: {self.surname}'
        )


best_student = Student('Ruoy', 'Eman', 'your_gender')
best_student.courses_in_progress += ['Python']

# cool_mentor = Mentor('Some', 'Buddy')
# cool_mentor.courses_attached += ['Python']
#
# cool_mentor.rate_hw(best_student, 'Python', 10)
# cool_mentor.rate_hw(best_student, 'Python', 10)
# cool_mentor.rate_hw(best_student, 'Python', 10)
#
# print(best_student.grades)

class Lecturer(Mentor):
    def __init__(self, name, surname):
        super().__init__(name, surname)
        self.grades = {}

    def get_average_grade(self):
        all_grades = []

        for grades in self.grades.values():
            all_grades += grades

        if len(all_grades) == 0:
            return 0

        return sum(all_grades) / len(all_grades)

    def __str__(self):
        return (
            f'Имя: {self.name}\n'
            f'Фамилия: {self.surname}\n'
            f'Средняя оценка за лекции: {self.get_average_grade()}'
        )

    def __lt__(self, other):
        return self.get_average_grade() < other.get_average_grade()

    def __gt__(self, other):
        return self.get_average_grade() > other.get_average_grade()

    def __eq__(self, other):
        return self.get_average_grade() == other.get_average_grade()


class Reviewer(Mentor):
    def rate_hw(self, student, course, grade):
        if isinstance(student, Student) and course in self.courses_attached and course in student.courses_in_progress:
            if course in student.grades:
                student.grades[course] += [grade]
            else:
                student.grades[course] = [grade]
        else:
            return 'Ошибка'
cool_reviewer = Reviewer('Some', 'Buddy')
cool_reviewer.courses_attached += ['Python']

cool_reviewer.rate_hw(best_student, 'Python', 10)
cool_reviewer.rate_hw(best_student, 'Python', 10)
cool_reviewer.rate_hw(best_student, 'Python', 10)

print(best_student.grades)

lecturer = Lecturer('Иван', 'Иванов')
reviewer = Reviewer('Пётр', 'Петров')
print(isinstance(lecturer, Mentor)) # True
print(isinstance(reviewer, Mentor)) # True
print(lecturer.courses_attached)    # []
print(reviewer.courses_attached)    # []

lecturer = Lecturer('Иван', 'Иванов')
reviewer = Reviewer('Пётр', 'Петров')
student = Student('Алёхина', 'Ольга', 'Ж')

student.courses_in_progress += ['Python', 'Java']
lecturer.courses_attached += ['Python', 'C++']
reviewer.courses_attached += ['Python', 'C++']

print(student.rate_lecture(lecturer, 'Python', 7))  # None
print(student.rate_lecture(lecturer, 'Java', 8))  # Ошибка
print(student.rate_lecture(lecturer, 'С++', 8))  # Ошибка
print(student.rate_lecture(reviewer, 'Python', 6))  # Ошибка

print(lecturer.grades)  # {'Python': [7]}

best_student.courses_in_progress += ['Git']
best_student.finished_courses += ['Введение в программирование']

print()
print(reviewer)

print()
print(lecturer)

print()
print(best_student)

second_student = Student('Анна', 'Счастная', 'Ж')
second_student.grades = {'Python': [8, 9, 8]}

print()
print('Сравнение студентов:')
print(best_student > second_student)   # True
print(best_student < second_student)   # False
print(best_student == second_student)  # False

second_lecturer = Lecturer('Антон', 'Смирнов')
second_lecturer.grades = {'Python': [6, 8]}

print()
print('Сравнение лекторов:')
print(lecturer > second_lecturer)   # False
print(lecturer < second_lecturer)   # False
print(lecturer == second_lecturer)  # True

mentor_2 = Mentor('Антон', 'Антонов')
reviewer_2 = Reviewer('Сергей', 'Сергеев')


def average_students(students, course):
    grades = []

    for student in students:
        if course in student.grades:
            grades += student.grades[course]
    if len(grades) == 0:
        return 0

    return sum(grades) / len(grades)



def average_lecturers(lecturers, course):
    grades = []

    for lecturer in lecturers:
        if course in lecturer.grades:
            grades += lecturer.grades[course]
    if len(grades) == 0:
        return 0

    return sum(grades) / len(grades)


students = [best_student, second_student]
lecturers = [lecturer, second_lecturer]

print(average_students(students, 'Python'))
print(average_lecturers(lecturers, 'Python'))
