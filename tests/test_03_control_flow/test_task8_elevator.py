# tests/test_03_control_flow/test_task8_elevator.py
"""
Тесты для задания 8: Лифт в жилом доме
"""

from tests.test_03_control_flow.conftest import run_student_code, get_module04_file


class TestTask8Elevator:
    """Тесты для задания 8: Лифт в жилом доме"""

    student_file = get_module04_file('task8_elevator.py')

    def test_low_rise(self):
        output = run_student_code(self.student_file, ["3", "12"])
        assert "Категория: малоэтажный дом" in output
        assert "Жильцов на этаже: 12" in output

    def test_mid_rise(self):
        output = run_student_code(self.student_file, ["10", "7"])
        assert "Категория: среднеэтажный" in output
        assert "Жильцов на этаже: 7" in output

    def test_high_rise(self):
        output = run_student_code(self.student_file, ["20", "8"])
        assert "Категория: высокоэтажный" in output
        assert "Жильцов на этаже: 8" in output

    def test_floor_out_of_range(self):
        output = run_student_code(self.student_file, ["0", "5"])
        assert "Этаж вне диапазона" in output
