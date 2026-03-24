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
            lecturer.grades.setdefault(course, []).append(grade)

    def average_grade(self):
        if not self.grades:
            return 0
        
        all_grades = [grade for grades in self.grades.values() for grade in grades]
        return sum(all_grades) / len(all_grades)

    def __str__(self):
        return(f'Имя: {self.name}\n'
               f'Фамилия: {self.surname}\n'
               f'Средняя оценка за домашние задания: {self.average_grade()}\n'
               f'Курсы в процессе изучения: {", ".join(self.courses_in_progress)}\n'
               f'Завершенные курсы: {", ".join(self.finished_courses)}')
    
    def compare(self, other_student):
        if not isinstance(other_student, Student):
            return 'Сравнивать можно только двух студентов'
        if self.average_grade() > other_student.average_grade():
            return f'{self.name} {self.surname} > {other_student.name} {other_student.surname}'
        elif self.average_grade() < other_student.average_grade():
            return f'{self.name} {self.surname} < {other_student.name} {other_student.surname}'
        else:
            return f'{self.name} {self.surname} = {other_student.name} {other_student.surname}'
 
 
        
class Mentor:
    def __init__(self, name, surname):
        self.name = name
        self.surname = surname
        self.courses_attached = []

class Lecturer(Mentor):
    def __init__(self, name, surname):
        super().__init__(name, surname)
        self.grades = {}
    
    def average_grade(self):
        if not self.grades:
            return 0
        
        all_grades = [grade for grades in self.grades.values() for grade in grades]
        return sum(all_grades) / len(all_grades)

    def __str__(self):
        return(f'Имя: {self.name}\n'
               f'Фамилия: {self.surname}\n'
               f'Средняя оценка за лекции: {self.average_grade()}') 
    
    def compare(self, other_Lector):
        if not isinstance(other_Lector, Lecturer):
            return 'Сравнивать можно только двух студентов'
        if self.average_grade() > other_Lector.average_grade():
            return f'{self.name} {self.surname} > {other_Lector.name} {other_Lector.surname}'
        elif self.average_grade() < other_Lector.average_grade():
            return f'{self.name} {self.surname} < {other_Lector.name} {other_Lector.surname}'
        else:
            return f'{self.name} {self.surname} = {other_Lector.name} {other_Lector.surname}'

class Reviewer(Mentor):
    def __init__(self, name, surname):
        super().__init__(name, surname)

    def rate_hw(self, student, course, grade):
        if isinstance(student, Student) and course in self.courses_attached and course in student.courses_in_progress:
            if course in student.grades:
                student.grades[course] += [grade]
            else:
                student.grades[course] = [grade]
        else:
            return 'Ошибка'

    def __str__(self):
        return(f'Имя: {self.name}\n'
               f'Фамилия: {self.surname}') 
    
def average_rate(persons, course):
    grades = [grade for person in persons for grade in person.grades[course]]
    return sum(grades) / len(grades)
    
stud1 = Student('Михаил', 'Крылов', 'М')
stud1.finished_courses += ['Java']
stud1.courses_in_progress += ['Python', 'C++']
stud2 = Student('Дарья', 'Зуева', 'Ж')
stud2.finished_courses += ['Java']
stud2.courses_in_progress += ['Python', 'C++']
lec1 = Lecturer('Лев', 'Сорокин')
lec1.courses_attached += ['Python', 'Java']
lec2 = Lecturer('Александра', 'Некрасова')
lec2.courses_attached += ['C++']
rev1 = Reviewer('Артур', 'Воробьев')
rev1.courses_attached += ['Python']
rev2 = Reviewer('Милана', 'Белякова')
rev2.courses_attached += ['C++', 'Java']

stud1.rate_lecture(lec1, 'Python', 10)
stud1.rate_lecture(lec2, 'C++', 8)
stud2.rate_lecture(lec1, 'Python', 9)
stud2.rate_lecture(lec2, 'C++', 10)
rev1.rate_hw(stud1, 'Python', 10)
rev1.rate_hw(stud2, 'Python', 10)
rev2.rate_hw(stud1, 'C++', 7)
rev2.rate_hw(stud2, 'C++', 10)

print(f'Студенты:\n\n{stud1}\n\n{stud2}\n\n')
print(stud1.compare(stud2))
print('--------------------------------')
print(f'Лекторы:\n\n{lec1}\n\n{lec2}\n\n')
print(lec1.compare(lec2))
print('--------------------------------')
print(f'Эксперты:\n\n{rev1}\n\n{rev2}')
print('--------------------------------')
print(f'Средняя оценка за домашнюю работу на курсе Python: {average_rate([stud1, stud2], "Python")}')
print(f'Средняя оценка за домашнюю работу на курсе C++: {average_rate([stud1, stud2], "C++")}')
print(f'Средняя оценка лекции на курсе Python: {average_rate([lec1], "Python")}')
print(f'Средняя оценка лекции на курсе C++: {average_rate([lec2], "C++")}')

# lecturer = Lecturer('Иван', 'Иванов')
# reviewer = Reviewer('Пётр', 'Петров')
# student = Student('Ольга', 'Алёхина', 'Ж')
 
# student.courses_in_progress += ['Python', 'Java']
# lecturer.courses_attached += ['Python', 'C++']
# reviewer.courses_attached += ['Python', 'C++']
 
# print(student)

# print(student.rate_lecture(lecturer, 'Python', 7))   # None
# print(student.rate_lecture(lecturer, 'Java', 8))     # Ошибка
# print(student.rate_lecture(lecturer, 'С++', 8))      # Ошибка
# print(student.rate_lecture(reviewer, 'Python', 6))   # Ошибка
 
# print(lecturer.grades)  # {'Python': [7]}  


# # lecturer = Lecturer('Иван', 'Иванов')
# # reviewer = Reviewer('Пётр', 'Петров')
# # print(isinstance(lecturer, Mentor)) # True
# # print(isinstance(reviewer, Mentor)) # True
# # print(lecturer.courses_attached)    # []
# # print(reviewer.courses_attached)    # []



# best_student = Student('Ruoy', 'Eman', 'your_gender')
# best_student.finished_courses += ['Git', 'Java']
# best_student.courses_in_progress += ['Python']
# best_student.grades['Git'] = [10, 10, 10, 10, 10]
# best_student.grades['Python'] = [10, 10]

# worst = Student('Ivan', 'Ivanov', 'male')
# worst.finished_courses += ['Git', 'Java']
# worst.courses_in_progress += ['Python']
# worst.grades['Git'] = [1, 1, 1, 10, 10]
# worst.grades['Python'] = [1, 10]

# print(best_student)
# print(lecturer)
# print(reviewer)

# print(best_student.compare(worst))
# # print(best_student.finished_courses)
# # print(best_student.courses_in_progress)
# # print(best_student.grades)
 
# # cool_mentor = Mentor('Some', 'Buddy')
# # cool_mentor.courses_attached += ['Python']
# # print(cool_mentor.courses_attached)