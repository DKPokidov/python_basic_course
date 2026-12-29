# tests/test_03_control_flow/test_task9_budget.py
"""
Тесты для задания 9: Бюджет на благоустройство
"""

from tests.test_03_control_flow.conftest import run_student_code, get_module04_file


class TestTask9Budget:
    """Тесты для задания 9: Бюджет на благоустройство"""

    student_file = get_module04_file('task9_budget.py')

    def test_three_projects_with_remainder(self):
        output = run_student_code(self.student_file, ["1000", "300"])
        assert "Проектов: 3" in output
        assert "Остаток: 100" in output

    def test_exact_budget(self):
        output = run_student_code(self.student_file, ["600", "300"])
        assert "Проектов: 2" in output
        assert "Остаток: 0" in output

    def test_zero_cost(self):
        output = run_student_code(self.student_file, ["500", "0"])
        assert "Стоимость должна быть больше нуля" in output
