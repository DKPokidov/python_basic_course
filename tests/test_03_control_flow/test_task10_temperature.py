# tests/test_03_control_flow/test_task10_temperature.py
"""
Тесты для задания 10: Средняя температура за неделю
"""

from tests.test_03_control_flow.conftest import run_student_code, get_module04_file


class TestTask10Temperature:
    """Тесты для задания 10: Средняя температура за неделю"""

    student_file = get_module04_file('task10_temperature.py')

    def test_first_day(self):
        output = run_student_code(self.student_file, [])
        assert "День 1: 12" in output

    def test_last_day(self):
        output = run_student_code(self.student_file, [])
        assert "День 7: 13" in output

    def test_average(self):
        output = run_student_code(self.student_file, [])
        assert "Средняя: 15.6" in output
