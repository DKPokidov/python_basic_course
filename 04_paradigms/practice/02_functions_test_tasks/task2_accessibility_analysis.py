"""
Задание 2: Анализ доступности

Градостроительная комиссия выясняет, в каких районах удобнее всего жить
людям с ограниченными возможностями: комиссии важно знать, сколько
социальных объектов в каждом районе оборудованы пандусами. Объект
считается доступным, если у него accessibility["ramp"] == True.

Функция accessibility_analysis(data) подсчитывает количество доступных
объектов в каждом районе и возвращает словарь {район: количество}.

Структура входных данных data:

    {"city": str, "year": int, "objects": [объекты]}

Каждый объект — словарь с полями "type", "name", "district", "capacity",
"coordinates", "accessibility", "services". Район объекта — значение поля
"district".
"""
def accessibility_analysis(data):
    result = {}
    for obj in data['objects']:
        result[obj['district']] = 0

    with_ramp = list(filter(lambda obj: obj['accessibility']['ramp'] == True, data['objects']))
    for obj in with_ramp:
        result[obj['district']] += 1
    return result
