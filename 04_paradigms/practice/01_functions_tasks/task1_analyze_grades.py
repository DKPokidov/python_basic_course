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


'''def analyze_grades(data):
    students_grades = {}  # оценки студентов
    course_grades = {}  # оценки курсов
    students_avg = {}  # средние баллы студентов
    course_avg = {}  # средние баллы курсов

    for name, course, grade in data:  # распаковываем каждый кортеж
        if name not in students_grades:  # если студент новый
            students_grades[name] = []  # создаём пустой список

        students_grades[name].append(grade)  # добавляем оценку

        if course not in course_grades:  # если курс новый
            course_grades[course] = []  # создаём пустой список

        course_grades[course].append(grade)  # добавляем оценку

    for name, grades in students_grades.items():  # перебираем имена и оценки
        students_avg[name] = round(sum(grades) / len(grades), 1)  # средний балл студента

    for course, grades in course_grades.items():  # перебираем курсы и оценки
        course_avg[course] = sum(grades) / len(grades)  # средний балл курса

    best_course = max(course_avg, key=course_avg.get)  # ключ с максимальным значением

    return {'students_avg': students_avg, 'best_course': best_course}'''


def analyze_grades(data):
    students = {}  # список оценок студентов в словаре
    courses = {}  # список оценок курсов в словаре

    for name, course, grade in data:  # распаковываем каждый кортеж
        if name not in students:  # если студент новый
            students[name] = []  # создаём пустой список

        students[name].append(grade)  # добавляем оценку

        if course not in courses:  # если курс новый
            courses[course] = []  # создаём пустой список

        courses[course].append(grade)  # добавляем оценку

    students_avg = {  # создаём словарь
        name: round(sum(grades) / len(grades), 1)  # ключ: средний балл
        for name, grades in students.items()  # перебираем имена и оценки
    }

    best_course = max(  # возвращаем название лучшего курса
        courses,  # перебираем ключи словаря
        key=lambda course: sum(courses[course]) / len(courses[course]),  # сравниваем по среднему баллу
        default=None  # если словарь пустой, возвращаем None
    )

    return {'students_avg': students_avg, 'best_course': best_course}