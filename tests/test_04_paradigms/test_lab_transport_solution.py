# tests/test_04_paradigms/test_lab_transport_solution.py
"""
Тесты для эталонного решения лабораторной работы:
Анализ транспортной ситуации в Центральном районе
"""

import importlib.util
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")

SOLUTION_FILE = os.path.join(
    os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))),
    "04_paradigms",
    "practice",
    "05_lab_transport",
    "lab_transport_solution.py",
)

spec = importlib.util.spec_from_file_location("lab_transport_solution", SOLUTION_FILE)
lab = importlib.util.module_from_spec(spec)
spec.loader.exec_module(lab)


class TestLabTransportSolution:
    """Проверка эталонного решения лабораторной работы"""

    def test_transport_stop_basics(self):
        stop = lab.TransportStop("Площадь Ленина", "bus", 120, passengers=150)
        assert stop.name == "Площадь Ленина"
        assert stop.transport_type == "bus"
        assert stop.base_passengers == 120
        assert stop.passengers == 150
        assert stop.load_factor() == 1.25
        assert stop.is_overloaded() is True
        assert str(stop) == (
            "Остановка 'Площадь Ленина' (bus): пассажиров=150, база=120, коэфф=1.25"
        )

        stop.add_passengers(30)
        assert stop.passengers == 180
        assert stop.load_factor() == 1.5

    def test_transport_stop_validation(self):
        assert lab.TransportStop("Пустая", "tram", 0).load_factor() == 0.0
        for bad_call in (
            lambda: lab.TransportStop("", "bus", 100),
            lambda: lab.TransportStop("X", "metro", 100),
            lambda: lab.TransportStop("X", "bus", -1),
            lambda: lab.TransportStop("X", "bus", 100, -1),
            lambda: lab.TransportStop("X", "bus", 100).add_passengers(-5),
        ):
            try:
                bad_call()
            except ValueError:
                pass
            else:
                raise AssertionError("Ожидалось ValueError")

    def test_monitored_stop(self):
        stop = lab.MonitoredStop("Вокзал", "bus", 200, passengers=260)
        assert isinstance(stop, lab.TransportStop)
        stop.record(8, 95)
        stop.record(8, 5)
        stop.record(17, 130)
        assert stop.hourly == {8: 100, 17: 130}
        assert stop.peak_hour() == (17, 130)
        assert stop.overloaded_hours(100) == [8, 17]
        assert stop.daily_total() == 230

        empty = lab.MonitoredStop("Нет данных", "tram", 100)
        assert empty.peak_hour() == (None, 0)
        assert empty.overloaded_hours(50) == []
        assert empty.daily_total() == 0

        for bad_call in (
            lambda: stop.record(24, 10),
            lambda: stop.record(-1, 10),
            lambda: stop.record(7, -3),
        ):
            try:
                bad_call()
            except ValueError:
                pass
            else:
                raise AssertionError("Ожидалось ValueError")

    def test_district_iterator(self):
        stops = [
            lab.TransportStop("Площадь Ленина", "bus", 120, passengers=150),
            lab.TransportStop("Улица Горького", "tram", 90, passengers=80),
            lab.MonitoredStop("Вокзал", "bus", 200, passengers=260),
            lab.MonitoredStop("Рынок", "tram", 110, passengers=140),
        ]
        assert [s.name for s in lab.DistrictIterator(stops)] == [s.name for s in stops]
        assert [s.name for s in lab.DistrictIterator(stops, transport_type="bus")] == [
            "Площадь Ленина", "Вокзал"
        ]
        assert [s.name for s in lab.DistrictIterator(stops, min_load=1.2)] == [
            "Площадь Ленина", "Вокзал", "Рынок"
        ]
        assert [
            s.name for s in lab.DistrictIterator(stops, transport_type="tram", min_load=1.2)
        ] == ["Рынок"]

    def test_top_stops_and_report(self):
        stops = [
            lab.TransportStop("Площадь Ленина", "bus", 120, passengers=150),
            lab.TransportStop("Улица Горького", "tram", 90, passengers=80),
            lab.MonitoredStop("Вокзал", "bus", 200, passengers=260),
            lab.MonitoredStop("Рынок", "tram", 110, passengers=140),
        ]
        assert [s.name for s in lab.top_stops(stops)] == [
            "Вокзал", "Площадь Ленина", "Рынок"
        ]
        report = lab.build_report(stops)
        assert "Всего остановок: 4" in report
        assert "Всего пассажиров: 630" in report
        assert "Перегруженных остановок: 3" in report
        assert "Самая загруженная: Вокзал (260)" in report
        assert "bus: остановок=2, пассажиров=410" in report
        assert "tram: остановок=2, пассажиров=220" in report

    def test_empty_report(self):
        report = lab.build_report([])
        assert "Всего остановок: 0" in report
        assert "Всего пассажиров: 0" in report
        assert "Самая загруженная" not in report
