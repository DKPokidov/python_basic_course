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
        pass

    def add_passengers(self, count):
        pass

    def load_factor(self):
        pass

    def is_overloaded(self, threshold=1.2):
        pass

    def __str__(self):
        pass


class MonitoredStop(TransportStop):
    def __init__(self, name, transport_type, base_passengers, passengers=0, hourly=None):
        pass

    def record(self, hour, count):
        pass

    def peak_hour(self):
        pass

    def overloaded_hours(self, threshold):
        pass

    def daily_total(self):
        pass


class DistrictIterator:
    def __init__(self, stops, transport_type=None, min_load=None):
        pass

    def __iter__(self):
        pass

    def __next__(self):
        pass


def top_stops(stops, n=3):
    pass


def build_report(stops):
    pass


if __name__ == "__main__":
    # TODO: создайте остановки, запишите данные, выведите отчёт
    pass
