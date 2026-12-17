
"""
Pytest test suite for calc.py (Lab 13).

Expected values are based on the specification in calc.py docstring.
The tests check the specification, not just the current implementation.
"""

import itertools

import pytest

from calc import gpa, letter_grade, scholarship, total_score


# 1. letter_grade

@pytest.mark.parametrize(
    "score, expected",
    [(95, "A"), (85, "B"), (75, "C"), (65, "D"), (30, "F")],
)
def test_letter_grade_normal(score, expected):
    assert letter_grade(score) == expected


@pytest.mark.parametrize(
    "score, expected",
    [
        (100, "A"), (90, "A"),
        (89.99, "B"), (80, "B"),
        (79.99, "C"), (70, "C"),
        (69.99, "D"), (60, "D"),
        (59.99, "F"), (0, "F"),
    ],
)
def test_letter_grade_boundaries(score, expected):
    assert letter_grade(score) == expected


@pytest.mark.parametrize("score", [-0.01, -1, -100, 100.01, 101, 1000])
def test_letter_grade_out_of_range_raises(score):
    with pytest.raises(ValueError):
        letter_grade(score)


def test_letter_grade_int_and_float_equivalent():
    assert letter_grade(90) == letter_grade(90.0) == "A"
    assert letter_grade(0) == letter_grade(0.0) == "F"


# 2. gpa

@pytest.mark.parametrize(
    "scores, expected",
    [([95], 4.0), ([85], 3.0), ([75], 2.0), ([65], 1.0), ([10], 0.0)],
)
def test_gpa_single_grade(scores, expected):
    assert gpa(scores) == pytest.approx(expected)


@pytest.mark.parametrize(
    "scores, expected",
    [
        ([95, 85], 3.5),
        ([95, 85, 75, 65, 55], 2.0),
        ([90, 90, 90], 4.0),
        ([59.99, 59.99], 0.0),
        ([95, 95, 10], 8 / 3),
    ],
)
def test_gpa_multiple_grades(scores, expected):
    assert gpa(scores) == pytest.approx(expected)


@pytest.mark.parametrize(
    "scores, expected",
    [
        ([89.99], 3.0), ([90], 4.0),
        ([79.99], 2.0), ([60], 1.0),
        ([0], 0.0), ([100], 4.0),
    ],
)
def test_gpa_boundary_scores(scores, expected):
    assert gpa(scores) == pytest.approx(expected)


@pytest.mark.parametrize("empty", [[], ()])
def test_gpa_empty_raises(empty):
    with pytest.raises(ValueError):
        gpa(empty)


@pytest.mark.parametrize("bad", [-1, 100.5, 101])
def test_gpa_invalid_score_in_list_raises(bad):
    with pytest.raises(ValueError):
        gpa([95, bad, 85])


def test_gpa_result_always_between_0_and_4():
    for scores in ([0], [100], [0, 100], [59.99, 60, 89.99, 90]):
        assert 0 <= gpa(scores) <= 4


def test_gpa_accepts_tuple():
    assert gpa((95, 85)) == pytest.approx(3.5)


# 3. scholarship

@pytest.mark.parametrize(
    "gpa_val, credits, expected",
    [(3.9, 18, 100), (3.5, 14, 70), (3.2, 10, 50), (2.0, 15, 0)],
)
def test_scholarship_normal_tiers(gpa_val, credits, expected):
    assert scholarship(gpa_val, credits, False) == expected


@pytest.mark.parametrize(
    "gpa_val, credits, expected",
    [
        (3.8, 15, 100),
        (3.8, 14, 70),
        (3.79, 15, 70),
        (3.4, 12, 70),
        (3.4, 11, 50),
        (3.39, 12, 50),
        (3.0, 0, 50),
        (2.99, 20, 0),
        (0, 0, 0),
        (4, 15, 100),
        (4, 1000, 100),
    ],
)
def test_scholarship_boundaries(gpa_val, credits, expected):
    assert scholarship(gpa_val, credits, False) == expected


@pytest.mark.parametrize(
    "gpa_val, credits",
    [(4.0, 30), (3.8, 15), (3.4, 12), (3.0, 0), (0, 0)],
)
def test_scholarship_violation_gives_zero(gpa_val, credits):
    assert scholarship(gpa_val, credits, True) == 0


@pytest.mark.parametrize(
    "gpa_val, credits",
    [(-0.01, 12), (4.01, 12), (-1, 0), (5, 20), (3.5, -1), (3.5, -100)],
)
@pytest.mark.parametrize("violation", [False, True])
def test_scholarship_invalid_input_raises(gpa_val, credits, violation):
    with pytest.raises(ValueError):
        scholarship(gpa_val, credits, violation)


def test_scholarship_only_returns_valid_amounts():
    for g, c, v in itertools.product(
        [0, 2.99, 3.0, 3.4, 3.8, 4],
        [0, 11, 12, 15],
        [False, True],
    ):
        assert scholarship(g, c, v) in {0, 50, 70, 100}


# 4. total_score

@pytest.mark.parametrize(
    "args, expected",
    [
        ((8, 30, 7, 9, 25), 79),
        ((5, 20, 5, 5, 15), 50),
        ((10, 40, 10, 10, 30), 100),
        ((0, 0, 0, 0, 0), 0),
    ],
)
def test_total_score_normal(args, expected):
    assert total_score(*args) == expected


@pytest.mark.parametrize(
    "args, expected",
    [
        ((10, 0, 0, 0, 0), 10),
        ((0, 40, 0, 0, 0), 40),
        ((0, 0, 10, 0, 0), 10),
        ((0, 0, 0, 10, 0), 10),
        ((0, 0, 0, 0, 30), 30),
        ((0, 0, 0, 0, 0), 0),
    ],
)
def test_total_score_component_boundaries_valid(args, expected):
    assert total_score(*args) == expected


# Only the lab=40.01 case is expected to fail.
@pytest.mark.parametrize(
    "args",
    [
        pytest.param((10.01, 20, 5, 5, 15), id="attendance_above_10"),
        pytest.param(
            (5, 40.01, 5, 5, 15),
            id="lab_above_40_by_0.01",
            marks=pytest.mark.xfail(
                strict=True,
                reason="calc.py нь lab-ийн дээд хязгаарыг 50 гэж буруу шалгаж байна",
            ),
        ),
        pytest.param((5, 20, 10.01, 5, 15), id="quiz1_above_10"),
        pytest.param((5, 20, 5, 10.01, 15), id="quiz2_above_10"),
        pytest.param((5, 20, 5, 5, 30.01), id="exam_above_30"),
    ],
)
def test_total_score_above_max_raises(args):
    with pytest.raises(ValueError):
        total_score(*args)


@pytest.mark.parametrize(
    "args",
    [
        pytest.param((-1, 20, 5, 5, 15), id="attendance_negative"),
        pytest.param((5, -1, 5, 5, 15), id="lab_negative"),
        pytest.param((5, 20, -1, 5, 15), id="quiz1_negative"),
        pytest.param((5, 20, 5, -1, 15), id="quiz2_negative"),
        pytest.param((5, 20, 5, 5, -1), id="exam_negative"),
    ],
)
def test_total_score_below_min_raises(args):
    with pytest.raises(ValueError):
        total_score(*args)


@pytest.mark.xfail(
    strict=True,
    reason="calc.py нь lab=41 үед ValueError үүсгэхгүй байна",
)
def test_total_score_lab_41_raises_value_error():
    with pytest.raises(ValueError):
        total_score(10, 41, 10, 10, 30)


@pytest.mark.parametrize("lab", [40.5, 45, 50])
@pytest.mark.xfail(
    strict=True,
    reason="calc.py нь lab-ийн 40-өөс их утгыг зөвшөөрч байна",
)
def test_total_score_lab_over_spec_limit_raises(lab):
    with pytest.raises(ValueError):
        total_score(5, lab, 5, 5, 15)


_LIMITS = [(0, 10), (0, 40), (0, 10), (0, 10), (0, 30)]


@pytest.mark.parametrize("args", list(itertools.product(*_LIMITS)))
def test_total_score_result_always_between_0_and_100(args):
    assert 0 <= total_score(*args) <= 100


@pytest.mark.xfail(
    strict=True,
    reason="calc.py нь lab=50 үед нийт оноог 110 болгож байна",
)
def test_total_score_never_exceeds_100():
    try:
        result = total_score(10, 50, 10, 10, 30)
    except ValueError:
        return
    assert result <= 100, f"total_score returned {result}, which is above 100"
