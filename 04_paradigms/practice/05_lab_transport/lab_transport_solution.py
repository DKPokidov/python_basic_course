# 04_paradigms/practice/05_lab_transport/lab_transport_solution.py
"""
Эталонное решение лабораторной работы «Анализ транспортной ситуации
в Центральном районе» (см. lab_transport.ipynb) — для преподавателя.

Студенты выполняют задание в ноутбуке lab_transport.ipynb.
"""


class TransportStop:
    """Базовая остановка общественного транспорта."""

    def __init__(self, name, transport_type, base_passengers, passengers=0):
        if not isinstance(name, str) or not name.strip():
            raise ValueError("name должен быть непустой строкой")
        if transport_type not in ("bus", "tram", "trolley"):
            raise ValueError("transport_type: bus/tram/trolley")
        if base_passengers < 0:
            raise ValueError("base_passengers >= 0")
        if passengers < 0:
            raise ValueError("passengers >= 0")
        self.name = name
        self.transport_type = transport_type
        self.base_passengers = base_passengers
        self.passengers = passengers

    def add_passengers(self, count):
        if count < 0:
            raise ValueError("count >= 0")
        self.passengers += count

    def load_factor(self):
        if self.base_passengers == 0:
            return 0.0
        return round(self.passengers / self.base_passengers, 2)

    def is_overloaded(self, threshold=1.2):
        return self.load_factor() >= threshold

    def __str__(self):
        return (
            f"Остановка '{self.name}' ({self.transport_type}): "
            f"пассажиров={self.passengers}, база={self.base_passengers}, "
            f"коэфф={self.load_factor()}"
        )


class MonitoredStop(TransportStop):
    """Остановка с почасовым мониторингом."""

    def __init__(self, name, transport_type, base_passengers, passengers=0, hourly=None):
        super().__init__(name, transport_type, base_passengers, passengers)
        self.hourly = dict(hourly) if hourly else {}

    def record(self, hour, count):
        if not isinstance(hour, int) or not (0 <= hour <= 23):
            raise ValueError("hour должен быть int в диапазоне 0..23")
        if count < 0:
            raise ValueError("count >= 0")
        self.hourly[hour] = self.hourly.get(hour, 0) + count

    def peak_hour(self):
        if not self.hourly:
            return (None, 0)
        hour = max(self.hourly, key=lambda h: self.hourly[h])
        return (hour, self.hourly[hour])

    def overloaded_hours(self, threshold):
        return sorted(h for h, c in self.hourly.items() if c >= threshold)

    def daily_total(self):
        return sum(self.hourly.values())


class DistrictIterator:
    """Итератор по списку остановок с фильтрацией."""

    def __init__(self, stops, transport_type=None, min_load=None):
        self.stops = stops
        self.transport_type = transport_type
        self.min_load = min_load
        self.index = 0

    def __iter__(self):
        self.index = 0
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
    """n остановок с наибольшим passengers (по убыванию, стабильно)."""
    return sorted(stops, key=lambda s: s.passengers, reverse=True)[:n]


def build_report(stops):
    """Строковый отчёт по району."""
    total_stops = len(stops)
    total_passengers = sum(s.passengers for s in stops)
    overloaded = sum(1 for s in stops if s.is_overloaded())
    busiest = max(stops, key=lambda s: s.passengers) if stops else None

    by_type = {}
    for s in stops:
        cnt, sm = by_type.get(s.transport_type, (0, 0))
        by_type[s.transport_type] = (cnt + 1, sm + s.passengers)

    lines = []
    lines.append("=== Отчёт по Центральному району ===")
    lines.append(f"Всего остановок: {total_stops}")
    lines.append(f"Всего пассажиров: {total_passengers}")
    lines.append(f"Перегруженных остановок: {overloaded}")
    if busiest is not None:
        lines.append(f"Самая загруженная: {busiest.name} ({busiest.passengers})")
    lines.append("По типам транспорта:")
    for t, (cnt, sm) in sorted(by_type.items()):
        lines.append(f"  {t}: остановок={cnt}, пассажиров={sm}")
    return "\n".join(lines)


if __name__ == "__main__":
    stops = [
        TransportStop("Площадь Ленина", "bus", 120, passengers=150),
        TransportStop("Улица Горького", "tram", 90, passengers=80),
        TransportStop("Проспект Мира", "trolley", 100, passengers=95),
        MonitoredStop("Вокзал", "bus", 200, passengers=260),
        MonitoredStop("Рынок", "tram", 110, passengers=140),
        MonitoredStop("Техникум", "trolley", 80, passengers=60),
        TransportStop("Парк культуры", "bus", 70, passengers=55),
    ]

    # почасовые данные
    vokzal = stops[3]
    for hour, cnt in [(7, 40), (8, 95), (9, 110), (17, 130), (18, 120), (19, 70)]:
        vokzal.record(hour, cnt)

    rynok = stops[4]
    for hour, cnt in [(8, 30), (12, 55), (17, 80), (18, 90)]:
        rynok.record(hour, cnt)

    tekhn = stops[5]
    for hour, cnt in [(7, 20), (8, 25), (13, 15), (17, 30)]:
        tekhn.record(hour, cnt)

    print("=== Все остановки ===")
    for s in stops:
        print(s)

    print()
    print(build_report(stops))

    print()
    print("=== Перегруженные остановки ===")
    for s in stops:
        if s.is_overloaded():
            print(s)

    print()
    print("=== Обход итератором: только bus ===")
    for s in DistrictIterator(stops, transport_type="bus"):
        print(s)

    print()
    print("=== Топ-3 остановки ===")
    for s in top_stops(stops, 3):
        print(s)

    print()
    print(f"Час пик на '{vokzal.name}': {vokzal.peak_hour()}")
    print(f"Перегруженные часы (>=100): {vokzal.overloaded_hours(100)}")
    print(f"Сумма за сутки: {vokzal.daily_total()}")
    print(f"Коэфф. загрузки: {vokzal.load_factor()}")
