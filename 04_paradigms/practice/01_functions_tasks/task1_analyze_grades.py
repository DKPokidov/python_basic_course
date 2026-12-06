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


def analyze_grades(data):
    student_sums = {}
    student_counts = {}
    course_sums = {}
    course_counts = {}

    for name, course, grade in data:
        student_sums[name] = student_sums.get(name, 0) + grade
        student_counts[name] = student_counts.get(name, 0) + 1

        course_sums[course] = course_sums.get(course, 0) + grade
        course_counts[course] = course_counts.get(course, 0) + 1

    students_avg = {
        name: round(student_sums[name] / student_counts[name], 1)
        for name in student_sums
    }

    best_course = None
    if course_sums:
        best_course = max(
            course_sums,
            key=lambda course: course_sums[course] / course_counts[course]
        )

    return {
        'students_avg': students_avg,
        'best_course': best_course
    }
