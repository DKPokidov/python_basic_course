# tests/test_03_control_flow/test_task6_crosswalk_signal.py
"""
Тесты для задания 6: Светофор на переходе
"""

from tests.test_03_control_flow.conftest import run_student_code, get_module04_file


class TestTask6CrosswalkSignal:
    """Тесты для задания 6: Светофор на переходе"""

    student_file = get_module04_file('task6_crosswalk_signal.py')

    def test_red(self):
        output = run_student_code(self.student_file, ["0"])
        assert "Подождите" in output

    def test_yellow(self):
        output = run_student_code(self.student_file, ["1"])
        assert "Подождите" in output

    def test_green(self):
        output = run_student_code(self.student_file, ["2"])
        assert "Можно переходить" in output

    def test_unknown_signal(self):
        output = run_student_code(self.student_file, ["7"])
        assert "Неизвестный сигнал" in output
