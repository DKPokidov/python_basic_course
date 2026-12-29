# tests/test_03_control_flow/test_task5_bus_stop.py
"""
Тесты для задания 5: Оценка загруженности остановки
"""

from tests.test_03_control_flow.conftest import run_student_code, get_module04_file


class TestTask5BusStop:
    """Тесты для задания 5: Оценка загруженности остановки"""

    student_file = get_module04_file('task5_bus_stop.py')

    def test_high_load(self):
        output = run_student_code(self.student_file, ["51"])
        assert "Загруженность: высокая" in output

    def test_medium_load_lower_bound(self):
        output = run_student_code(self.student_file, ["10"])
        assert "Загруженность: средняя" in output

    def test_medium_load_upper_bound(self):
        output = run_student_code(self.student_file, ["50"])
        assert "Загруженность: средняя" in output

    def test_low_load(self):
        output = run_student_code(self.student_file, ["0"])
        assert "Загруженность: низкая" in output

    def test_negative_passengers(self):
        output = run_student_code(self.student_file, ["-5"])
        assert "Количество пассажиров не может быть отрицательным" in output
