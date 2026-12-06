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
    student_sum = {} #сумма оценок (имя: сумма)
    student_count = {} #сколько оценок (имя: количество)
    course_sum = {} #сумма оценок (курс: сумма)
    course_count = {} #сколько оценок (курс: количество)

    for name, course, grade in data:
        if name in student_sum:
            student_sum[name] += grade
            student_count[name] += 1
        else:
            student_sum[name] = grade
            student_count[name] = 1

        if course in course_sum:
            course_sum[course] += grade
            course_count[course] += 1
        else:
            course_sum[course] = grade
            course_count[course] = 1

    students_avg = {}
    for name in student_sum:
        students_avg[name] = round(student_sum[name] / student_count[name], 1)

    best_course = None
    best_avg = -1
    for course in course_sum:
        avg = course_sum[course] / course_count[course]
        if avg > best_avg: #при равенстве остаётся первый
            best_avg = avg
            best_course = course

    return {'students_avg': students_avg, 'best_course': best_course}
