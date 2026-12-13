# 04_paradigms/practice/05_lab_transport/lab_transport_task.py
"""
Лабораторная работа: Анализ транспортной ситуации в Центральном районе

Время выполнения: 1,5 часа.
Тема: ООП, наследование, итераторы.

Сюжет
-----
Вы — аналитик в отделе транспорта администрации областного центра.
В Центральном районе работают остановки общественного транспорта трёх
видов: автобусы, трамваи и троллейбусы. По каждой остановке известны
базовый пассажиропоток (чел./час) и данные мониторинга по часам суток.

Ваша задача — построить небольшую объектную модель, которая:
  1. Хранит остановки и позволяет добавлять пассажиров.
  2. Выявляет перегруженные остановки и часы пик.
  3. Умеет обходить остановки с фильтрацией (по типу транспорта,
     по минимальной загрузке) с помощью собственного итератора.
  4. Выводит отчёт по району.

Требования к реализации
-----------------------
1. Базовый класс TransportStop
   Атрибуты (в __init__):
       name            — название остановки (str)
       transport_type  — тип транспорта: "bus", "tram", "trolley" (str)
       base_passengers — базовый пассажиропоток, чел./час (int/float)
       passengers      — текущее число пассажиров за смену (int), по умолчанию 0
   Методы:
       add_passengers(count) — добавляет count к passengers (count >= 0,
                               иначе ValueError)
       load_factor()         — возвращает passengers / base_passengers
                               (округление до 2 знаков; если base_passengers == 0 — 0.0)
       is_overloaded(threshold=1.2) — True, если load_factor() >= threshold
       __str__() — строка вида:
           "Остановка 'X' (bus): пассажиров=..., база=..., коэфф=..."

2. Класс MonitoredStop — наследник TransportStop
   Дополнительный атрибут:
       hourly — словарь {час (int 0..23): число пассажиров (int)}
   Методы:
       record(hour, count) — записывает count пассажиров за час hour.
                            hour должен быть в 0..23, count >= 0, иначе ValueError.
                            Добавляет count к hourly[hour] (накопление).
       peak_hour()         — возвращает кортеж (час, число пассажиров) для часа
                            с максимальным числом пассажиров.
                            Если данных нет — (None, 0).
       overloaded_hours(threshold) — список часов, в которые число пассажиров
                            >= threshold (порог по абсолютному числу).
       daily_total()       — сумма пассажиров по всем часам.

3. Класс DistrictIterator — итератор по списку остановок
   __init__(stops, transport_type=None, min_load=None):
       stops           — список остановок (TransportStop / MonitoredStop)
       transport_type  — если задан, отдавать только остановки этого типа
       min_load        — если задан, отдавать только остановки, у которых
                        load_factor() >= min_load
   Реализовать __iter__ и __next__ (StopIteration по окончании).

4. Функция top_stops(stops, n=3)
   Возвращает список из n остановок с наибольшим passengers (по убыванию).
   При равенстве — в порядке появления в списке.

5. Функция build_report(stops)
   Возвращает строку-отчёт:
       - общее число остановок
       - общее число пассажиров
       - число перегруженных остановок (is_overloaded())
       - самая загруженная остановка (по passengers)
       - разбивка по типам транспорта: количество и сумма пассажиров

6. Демонстрация (блок if __name__ == "__main__")
   Создайте не менее 6 остановок (минимум 2 каждого типа, минимум 3 —
   MonitoredStop). Запишите почасовые данные для MonitoredStop.
   Выведите:
       - все остановки;
       - отчёт по району;
       - список перегруженных остановок;
       - обход итератором по типу "bus";
       - топ-3 остановки;
       - для одной MonitoredStop: час пик и перегруженные часы.

Подсказки
---------
  - Используйте super().__init__(...) в наследнике.
  - В __next__ храните индекс и пропускайте неподходящие элементы.
  - Для top_stops удобно использовать sorted с key, сохраняя стабильность.

Заготовки (заполните pass)
--------------------------
"""


class TransportStop:
    def __init__(self, name, transport_type, base_passengers, passengers=0):
        # TODO: валидация и инициализация
        if not isinstance(name, str) or not name.strip():
            raise ValueError("Invalid name")
        if transport_type not in ["bus", "tram", "trolley"]:
            raise ValueError("Invalid transport type")
        if not isinstance(base_passengers, (int, float)) or base_passengers < 0:
            raise ValueError("Base passengers must be a non-negative number")
        if not isinstance(passengers, int) or passengers < 0:
            raise ValueError("Passengers must be a non-negative number")

        self.name = name
        self.transport_type = transport_type
        self.base_passengers = base_passengers
        self.passengers = passengers

    def add_passengers(self, count):
        '''add_passengers(count) — добавляет count к passengers (count >= 0,
                                       иначе ValueError)'''
        if not isinstance(count, int) or count < 0:
            raise ValueError("Count must be a non-negative number")
        self.passengers += count

    def load_factor(self):
        '''возвращает passengers / base_passengers (округление до 2 знаков; если base_passengers == 0 — 0.0)'''
        return round(self.passengers / self.base_passengers, 2) if self.base_passengers > 0 else 0.0

    def is_overloaded(self, threshold=1.2):
        '''is_overloaded(threshold=1.2) — True, если load_factor() >= threshold'''
        return self.load_factor() >= threshold


    def __str__(self):
        '''"Остановка 'X' (bus): пассажиров=..., база=..., коэфф=..."'''
        return f"Остановка '{self.name}' ({self.transport_type}): пассажиров={self.passengers}, база={self.base_passengers}, коэфф={self.load_factor()}"


class MonitoredStop(TransportStop):
    def __init__(self, name, transport_type, base_passengers, passengers=0, hourly=None):
        super().__init__(name, transport_type, base_passengers, passengers)
        self.hourly = hourly if hourly is not None else {}

    def record(self, hour, count):
        '''записывает count пассажиров за час hour.
                            hour должен быть в 0..23, count >= 0, иначе ValueError.
                            Добавляет count к hourly[hour] (накопление).'''
        if not isinstance(hour, int) or hour > 23 or hour < 0:
            raise ValueError("Hour must be between 0 and 23")
        if not isinstance(count, int) or count < 0:
            raise ValueError("Count must be a non-negative integer")
        if hour not in self.hourly:
            self.hourly[hour] = count
        else:
            self.hourly[hour] += count

    def peak_hour(self):
        '''возвращает кортеж (час, число пассажиров) для часа
                            с максимальным числом пассажиров.
                            Если данных нет — (None, 0).'''
        if not self.hourly:
            return (None, 0)

        return max(self.hourly.items(), key=lambda hourly: hourly[1])
        
    def overloaded_hours(self, threshold):
        '''overloaded_hours(threshold) — список часов, в которые число пассажиров
                                    >= threshold (порог по абсолютному числу).'''
        overloaded_hours = []
        for hour, passengers in self.hourly.items():

            if passengers >= threshold:
                overloaded_hours.append(hour)
        return overloaded_hours


    def daily_total(self):
        '''daily_total()       — сумма пассажиров по всем часам.'''
        day_total = 0
        for passengers in self.hourly.values():
            day_total += passengers
        return day_total


class DistrictIterator:
    def __init__(self, stops, transport_type=None, min_load=None):
        self.stops = stops
        self.transport_type = transport_type
        self.min_load = min_load
        self.index = 0

    def __iter__(self):
        return self

    def __next__(self):
        while self.index < len(self.stops):
            stop = self.stops[self.index]
            self.index += 1
            if self.transport_type is not None and stop.transport_type != self.transport_type:
                continue
            if self.min_load is not None and stop.load_factor() < self.min_load:
                continue
            return stop
        raise StopIteration


def top_stops(stops, n=3):
    '''Возвращает список из n остановок с наибольшим passengers (по убыванию).
       При равенстве — в порядке появления в списке.'''
    sorted_stops = sorted(stops, key=lambda stop: stop.passengers, reverse=True)
    return sorted_stops[:n]


def build_report(stops):
    '''Функция build_report(stops)
   Возвращает строку-отчёт:
       - общее число остановок
       - общее число пассажиров
       - число перегруженных остановок (is_overloaded())
       - самая загруженная остановка (по passengers)
       - разбивка по типам транспорта: количество и сумма пассажиров'''
    total_stops = len(stops)
    total_passengers = sum(stop.passengers for stop in stops)
    overloaded_stops = 0
    for stop in stops:
        if stop.is_overloaded():
            overloaded_stops += 1
    top = top_stops(stops, n=1)
    most_overloaded_stop = top[0].name if top else 'нет'
    sort_by_type = {}
    for stop in stops:
        if stop.transport_type not in sort_by_type:
            sort_by_type[stop.transport_type] = {'количество': 0, 'сумма пассажиров': 0}
        sort_by_type[stop.transport_type]['количество'] += 1
        sort_by_type[stop.transport_type]['сумма пассажиров'] += stop.passengers

    lines = [f'Общее число остановок: {total_stops}',
             f'Общее число пассажиров: {total_passengers}',
             f'Число перегруженных остановок: {overloaded_stops}',
             f'Самая загруженная остановка: {most_overloaded_stop}'
             ]
    for transport_type, info in sort_by_type.items():
        lines.append(f"Тип транспорта {transport_type}, количество: {info['количество']}, сумма пассажиров: {info['сумма пассажиров']}")

    return '\n'.join(lines)

        


if __name__ == "__main__":
    # TODO: создайте остановки, запишите данные, выведите отчёт
    s1 = TransportStop("Площадь Ленина", "bus", 100, 130)
    s2 = TransportStop("Улица Мира", "tram", 80, 50)
    s3 = TransportStop("Парк Культуры", "trolley", 90, 110)

    m1 = MonitoredStop("Центральный рынок", "bus", 150, 200)
    m2 = MonitoredStop("Вокзал", "tram", 200, 260)
    m3 = MonitoredStop("Университет", "trolley", 120, 90)

    m1.record(8, 90)
    m1.record(9, 120)
    m2.record(8, 150)
    m3.record(14, 60)

    stops = [s1, s2, s3, m1, m2, m3]

    print("--- Все остановки ---")
    for stop in stops:
        print(stop)

    print("\n--- Отчёт по району ---")
    print(build_report(stops))

    print("\n--- Перегруженные остановки ---")
    for stop in DistrictIterator(stops, min_load=1.2):
        print(stop)

    print("\n--- Остановки типа 'bus' ---")
    for stop in DistrictIterator(stops, transport_type="bus"):
        print(stop)

    print("\n--- Топ-3 остановки ---")
    for stop in top_stops(stops, n=3):
        print(stop)

    print(f"\n--- Статистика по остановке:'{m1.name}' ---")
    print(f"Час пик: {m1.peak_hour()}")
    print(f"Перегруженные часы (>= 100): {m1.overloaded_hours(100)}")