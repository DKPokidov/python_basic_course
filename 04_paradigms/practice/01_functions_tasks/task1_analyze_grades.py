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
    students = {}
    courses = {}
    for name, course, grade in data:
        if name in students:
            students[name][0] += grade
            students[name][1] += 1
        else:
            students[name] = [grade, 1]

        if course in courses:
            courses[course][0] += grade
            courses[course][1] += 1
        else:
            courses[course] = [grade, 1]
    averages = {}
    for name, grades in students.items():
        averages[name] = grades[0] / grades[1]

    course_averages = {}
    for course, grades in courses.items():
        course_averages[course] = grades[0] / grades[1]
    best_course = max(course_averages, key=course_averages.get)
    return {
    'students_avg': averages,
    'best_course': best_course
     }
