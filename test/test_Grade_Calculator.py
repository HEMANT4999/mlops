import pytest
from src.Student_Grade_Calculator import calculate_average, get_grade


def test_calculate_average():
    assert calculate_average([90, 80, 70, 60, 50]) == 70.0


def test_grade_a_plus():
    assert get_grade(95) == "A+"


def test_grade_a():
    assert get_grade(80) == "A"


def test_grade_b():
    assert get_grade(65) == "B"


def test_grade_c():
    assert get_grade(55) == "C"


def test_grade_fail():
    assert get_grade(40) == "Fail"


def test_invalid_less_subjects():
    with pytest.raises(ValueError):
        calculate_average([90, 80, 70])


def test_invalid_marks_range():
    with pytest.raises(ValueError):
        calculate_average([90, 80, 70, 60, 110])
