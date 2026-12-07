"""
Задание 3: Район

Архитектурное бюро проектирует новый квартал. Квартал — это набор зданий.
Бюро нужно уметь считать квартал целиком: суммарную высоту застройки
(вдруг какие-то здания закрывают вид) и находить здания определённого типа,
например все жилые.

Создайте класс District, который хранит список зданий в атрибуте buildings.
Здания — любые объекты с атрибутами name, height и type. Методы:
- add_building(building) — добавляет здание в список buildings;
- get_total_height() — возвращает суммарную высоту всех зданий
  (сумму значений атрибута height);
- get_buildings_by_type(building_type) — возвращает список имён (атрибут
  name) зданий, у которых атрибут type == building_type, в порядке добавления.
"""


class District:
    def __init__(self, buildings=[]):
        self.buildings = buildings

    def add_building(self, building):
        self.buildings.append(building)

    def get_total_height(self):
        total = 0
        for building in self.buildings:
            total += building.height
        return total

    def get_buildings_by_type(self, building_type):
        res = []
        for building in self.buildings:
            if building.type == building_type:
                res.append(building.name)
        return res
