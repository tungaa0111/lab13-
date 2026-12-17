import pytest

import calc


@pytest.mark.parametrize(
    "score, expected",
    [
        (0, "F"),
        (59.99, "F"),
        (60, "D"),
        (70, "C"),
        (80, "B"),
        (90, "A"),
        (100, "A"),
    ],
)
def test_letter_grade_boundaries(score, expected):
    assert calc.letter_grade(score) == expected


@pytest.mark.parametrize("score", [-1, 101])
def test_letter_grade_rejects_out_of_range(score):
    with pytest.raises(ValueError):
        calc.letter_grade(score)


def test_gpa_calculates_average():
    assert calc.gpa([90, 80, 70, 60, 50]) == 2


def test_gpa_rejects_empty_list():
    with pytest.raises(ValueError):
        calc.gpa([])


@pytest.mark.parametrize(
    "gpa_val, credits, expected",
    [
        (3.8, 15, 100),
        (3.4, 12, 70),
        (3.0, 10, 50),
        (2.9, 15, 0),
    ],
)
def test_scholarship_levels(gpa_val, credits, expected):
    assert calc.scholarship(gpa_val, credits, False) == expected


def test_scholarship_is_zero_when_there_is_violation():
    assert calc.scholarship(4.0, 20, True) == 0


@pytest.mark.parametrize(
    "gpa_val, credits",
    [
        (-1, 15),
        (4.1, 15),
        (3.5, -1),
    ],
)
def test_scholarship_rejects_invalid_inputs(gpa_val, credits):
    with pytest.raises(ValueError):
        calc.scholarship(gpa_val, credits, False)


def test_total_score_calculates_valid_inputs():
    assert calc.total_score(10, 40, 10, 10, 30) == 100


@pytest.mark.parametrize(
    "args",
    [
        (-1, 20, 5, 5, 15),
        (11, 20, 5, 5, 15),
        (10, -1, 5, 5, 15),
        (10, 20, 11, 5, 15),
        (10, 20, 5, 11, 15),
        (10, 20, 5, 5, 31),
    ],
)
def test_total_score_rejects_invalid_inputs(args):
    with pytest.raises(ValueError):
        calc.total_score(*args)


@pytest.mark.xfail(
    strict=True,
    reason="Спецификацийн дагуу lab 40-өөс их бол ValueError гарах ёстой",
)
def test_total_score_rejects_lab_above_40():
    with pytest.raises(ValueError):
        calc.total_score(10, 41, 10, 10, 30)


@pytest.mark.parametrize(
    "att, lab, quiz1, quiz2, exam",
    [
        (0, 0, 0, 0, 0),
        (10, 40, 10, 10, 30),
        (5, 20, 5, 5, 15),
    ],
)
def test_total_score_valid_boundary_combinations(att, lab, quiz1, quiz2, exam):
    result = calc.total_score(att, lab, quiz1, quiz2, exam)
    assert result == att + lab + quiz1 + quiz2 + exam
    assert 0 <= result <= 100
