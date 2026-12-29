# tests/test_03_control_flow/test_task7_park_benches.py
"""
Тесты для задания 7: Скамейки в парке
"""

from tests.test_03_control_flow.conftest import run_student_code, get_module04_file


class TestTask7ParkBenches:
    """Тесты для задания 7: Скамейки в парке"""

    student_file = get_module04_file('task7_park_benches.py')

    def test_central_park(self):
        output = run_student_code(self.student_file, ["Центральный"])
        assert "Скамеек: 40" in output

    def test_northern_park_lowercase(self):
        output = run_student_code(self.student_file, ["северный"])
        assert "Скамеек: 25" in output

    def test_eastern_park_spaces_and_uppercase(self):
        output = run_student_code(self.student_file, ["  ВОСТОЧНЫЙ  "])
        assert "Скамеек: 18" in output

    def test_park_not_found(self):
        output = run_student_code(self.student_file, ["Неизвестный"])
        assert "Парк не найден" in output
