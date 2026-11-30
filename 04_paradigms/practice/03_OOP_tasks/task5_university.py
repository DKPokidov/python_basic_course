"""
Задание 5: Университет

В деканате завели электронный журнал успеваемости. Нужна модель студента
(имя, группа, средний балл) и модель университета — чтобы зачислять
студентов, формировать списки лучших для стипендии и находить студентов
по группам для объявлений.

Создайте класс Student:
- атрибуты: name, group, average_grade;
- в __init__ начальная оценка не должна превышать 5.0 (если передано
  больше — ограничьте до 5.0);
- метод improve_grade(points) увеличивает average_grade на points,
  но не более 5.0;
- метод __repr__ возвращает строку, содержащую имя, группу и оценку.

Создайте класс University:
- атрибуты: name и students (список, по умолчанию пустой);
- enroll_student(student) — добавляет студента;
- get_top_students(n) — возвращает n лучших студентов
  (по average_grade, по убыванию);
- get_students_by_group(group_name) — возвращает список студентов
  указанной группы в порядке зачисления.
"""


class Student:
    def __init__(self, name, group, average_grade):
        self.name = name
        self.group = group
        self.average_grade = average_grade if average_grade <= 5.0 else 5.0

    def improve_grade(self, points):
        self.average_grade = self.average_grade + \
            points if self.average_grade + points <= 5.0 else 5.0

    def __repr__(self) -> str:
        return f'{self.name} {self.group} {self.average_grade}'


class University:
    def __init__(self, name, students=[]):
        self.name = name
        self.students = students

    def enroll_student(self, student: Student):
        self.students.append(student)

    def get_top_students(self, n):
        return sorted([student for student in self.students], key=lambda x: x.average_grade, reverse=True)[:n]

    def get_students_by_group(self, group_name):
        return [student for student in self.students if student.group == group_name]
