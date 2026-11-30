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
    for object in data['objects']:
        if object['accessibility']['ramp'] == True:
            district = object['district']
            count = result.get(district, 0)
            result.update({object['district']: count + 1 })
    return result
            
