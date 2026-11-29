"""
Задание 1: Фильтрация по типу объекта

Мэрия готовит интерактивную карту города и хочет показать на ней только
школы (тип "school"). В общей базе — сотни объектов разных типов, ваша
задача — отобрать из неё только нужные.

Напишите функцию filter_by_type(data, obj_type), которая принимает
словарь data и строку obj_type (например, "school") и возвращает список
названий объектов заданного типа.

Структура входных данных data:

    {"city": str, "year": int, "objects": [объекты]}

Каждый объект — словарь с полями "type", "name", "district", "capacity",
"coordinates", "accessibility", "services".

Возвращается список значений поля "name" для объектов, у которых
"type" == obj_type, в порядке их следования в данных.
"""


def filter_by_type(data, obj_type):
    # return [obj['name'] for obj in data['objects'] if obj['type'] == obj_type]
    result = []
    for obj in data['objects']:
        if obj['type'] == obj_type:
            result.append(obj['name'])
    return result   