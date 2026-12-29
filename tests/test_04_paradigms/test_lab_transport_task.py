# tests/test_04_paradigms/test_lab_transport_task.py
"""
Тесты для лабораторной работы: Анализ транспортной ситуации в Центральном районе
"""

import importlib.util
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")


def load_lab_module(task_file):
    spec = importlib.util.spec_from_file_location("lab_transport_task", task_file)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


class TestLabTransportTask:
    """Тесты для lab_transport_task.py"""

    task_file = os.path.join(
        os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))),
        "04_paradigms",
        "practice",
        "05_lab_transport",
        "lab_transport_task.py",
    )

    @staticmethod
    def assert_raises_value_error(call):
        try:
            call()
        except ValueError:
            return
        raise AssertionError("Ожидалось ValueError")

    def test_transport_stop_attributes_and_methods(self):
        mod = load_lab_module(self.task_file)
        stop = mod.TransportStop("Площадь Ленина", "bus", 120, passengers=150)
        assert stop.name == "Площадь Ленина"
        assert stop.transport_type == "bus"
        assert stop.base_passengers == 120
        assert stop.passengers == 150
        assert stop.load_factor() == 1.25
        assert stop.is_overloaded() is True
        assert stop.is_overloaded(threshold=2.0) is False
        assert str(stop) == (
            "Остановка 'Площадь Ленина' (bus): пассажиров=150, база=120, коэфф=1.25"
        )

        stop.add_passengers(30)
        assert stop.passengers == 180
        assert stop.load_factor() == 1.5

    def test_transport_stop_zero_base(self):
        mod = load_lab_module(self.task_file)
        stop = mod.TransportStop("Пустая", "tram", 0)
        assert stop.passengers == 0
        assert stop.load_factor() == 0.0
        assert stop.is_overloaded() is False

    def test_transport_stop_validation(self):
        mod = load_lab_module(self.task_file)
        for bad_call in (
            lambda: mod.TransportStop("", "bus", 100),
            lambda: mod.TransportStop("X", "metro", 100),
            lambda: mod.TransportStop("X", "bus", -1),
            lambda: mod.TransportStop("X", "bus", 100, -1),
            lambda: mod.TransportStop("X", "bus", 100).add_passengers(-5),
        ):
            self.assert_raises_value_error(bad_call)

    def test_monitored_stop(self):
        mod = load_lab_module(self.task_file)
        stop = mod.MonitoredStop("Вокзал", "bus", 200, passengers=260)
        assert isinstance(stop, mod.TransportStop)
        stop.record(8, 95)
        stop.record(8, 5)
        stop.record(17, 130)
        assert stop.hourly == {8: 100, 17: 130}
        assert stop.peak_hour() == (17, 130)
        assert stop.overloaded_hours(100) == [8, 17]
        assert stop.daily_total() == 230

        empty = mod.MonitoredStop("Нет данных", "tram", 100)
        assert empty.peak_hour() == (None, 0)
        assert empty.overloaded_hours(50) == []
        assert empty.daily_total() == 0

    def test_monitored_stop_validation(self):
        mod = load_lab_module(self.task_file)
        stop = mod.MonitoredStop("Вокзал", "bus", 200)
        for bad_call in (
            lambda: stop.record(24, 10),
            lambda: stop.record(-1, 10),
            lambda: stop.record(7, -3),
        ):
            self.assert_raises_value_error(bad_call)

    def test_district_iterator(self):
        mod = load_lab_module(self.task_file)
        stops = [
            mod.TransportStop("Площадь Ленина", "bus", 120, passengers=150),
            mod.TransportStop("Улица Горького", "tram", 90, passengers=80),
            mod.MonitoredStop("Вокзал", "bus", 200, passengers=260),
            mod.MonitoredStop("Рынок", "tram", 110, passengers=140),
        ]
        iterator = mod.DistrictIterator(stops, transport_type="bus")
        assert [s.name for s in iterator] == ["Площадь Ленина", "Вокзал"]
        # Итератор должен перезапускаться при повторном вызове __iter__
        assert [s.name for s in iterator] == ["Площадь Ленина", "Вокзал"]
        assert [s.name for s in mod.DistrictIterator(stops)] == [s.name for s in stops]
        assert [s.name for s in mod.DistrictIterator(stops, min_load=1.2)] == [
            "Площадь Ленина", "Вокзал", "Рынок"
        ]
        assert [
            s.name
            for s in mod.DistrictIterator(stops, transport_type="tram", min_load=1.2)
        ] == ["Рынок"]
        assert list(mod.DistrictIterator([], transport_type="bus")) == []

    def test_top_stops(self):
        mod = load_lab_module(self.task_file)
        stops = [
            mod.TransportStop("A", "bus", 100, passengers=80),
            mod.TransportStop("B", "tram", 100, passengers=150),
            mod.TransportStop("C", "trolley", 100, passengers=150),
            mod.TransportStop("D", "bus", 100, passengers=120),
        ]
        assert [s.name for s in mod.top_stops(stops)] == ["B", "C", "D"]
        assert [s.name for s in mod.top_stops(stops, n=2)] == ["B", "C"]
        assert [s.name for s in mod.top_stops(stops, n=10)] == ["B", "C", "D", "A"]

    def test_build_report(self):
        mod = load_lab_module(self.task_file)
        stops = [
            mod.TransportStop("Площадь Ленина", "bus", 120, passengers=150),
            mod.TransportStop("Улица Горького", "tram", 90, passengers=80),
            mod.MonitoredStop("Вокзал", "bus", 200, passengers=260),
            mod.MonitoredStop("Рынок", "tram", 110, passengers=140),
        ]
        report = mod.build_report(stops)
        assert "Всего остановок: 4" in report
        assert "Всего пассажиров: 630" in report
        assert "Перегруженных остановок: 3" in report
        assert "Самая загруженная: Вокзал (260)" in report
        assert "bus: остановок=2, пассажиров=410" in report
        assert "tram: остановок=2, пассажиров=220" in report

    def test_build_report_empty(self):
        mod = load_lab_module(self.task_file)
        report = mod.build_report([])
        assert "Всего остановок: 0" in report
        assert "Всего пассажиров: 0" in report
        assert "Самая загруженная" not in report
