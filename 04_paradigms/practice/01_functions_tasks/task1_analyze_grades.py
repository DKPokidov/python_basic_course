"""
Задание 1: Анализ успеваемости студентов

Вы — аналитик в деканате. После сессии у вас стопка журналов: по каждому
студенту и каждой дисциплине есть запись с оценкой. Один и тот же студент
встречается несколько раз — по разу на дисциплину. Деканат хочет знать
два числа: средний балл каждого студента и курс, который сдавался
лучше всех.

Напишите функцию analyze_grades(data), где data — список кортежей
(имя студента, курс, оценка). Функция за один проход:

1) считает средний балл каждого студента (сумма оценок / число оценок),
   округлённый до 1 знака;
2) находит курс с наибольшим средним баллом среди всех своих студентов.
   Если у нескольких курсов средние баллы совпали, берётся курс, первым
   встретившийся в данных.

Функция ничего не печатает и возвращает словарь:
    {'students_avg': {имя: средний_балл}, 'best_course': название_курса}
"""


def analyze_grades(data: list):
    students = {}
    disciplines = {}
    discs = []
    for name, disc, grade in data:
        if name not in students.keys():
            students[name] = []
        students[name].append(grade)
        if disc not in disciplines:
            disciplines[disc] = []
            discs.append(disc)
        disciplines[disc].append(grade)
    students = {student: sum(
        students[student]) / len(students[student]) for student in students.keys()}
    return {'students_avg': students, 'best_course': max([[sum(disciplines[disc]) / len(disciplines[disc]), disc] for disc in discs], key=lambda x: x[0])[1]}
