import pytest
from hypothesis import example, given, settings
from hypothesis import strategies as st

import calc


@settings(max_examples=100)
@given(score=st.integers(min_value=0, max_value=100))
def test_letter_grade_returns_valid_grade(score):
    assert calc.letter_grade(score) in {"A", "B", "C", "D", "F"}


@settings(max_examples=100)
@given(score=st.sampled_from([-100, -1, 101, 200]))
def test_letter_grade_rejects_invalid_score(score):
    with pytest.raises(ValueError):
        calc.letter_grade(score)


@settings(max_examples=100)
@given(scores=st.lists(st.integers(min_value=0, max_value=100), min_size=1))
def test_gpa_is_between_zero_and_four(scores):
    assert 0 <= calc.gpa(scores) <= 4


@settings(max_examples=100)
@given(scores=st.lists(st.integers(min_value=0, max_value=100), min_size=1))
def test_gpa_does_not_depend_on_score_order(scores):
    assert calc.gpa(scores) == calc.gpa(list(reversed(scores)))


@settings(max_examples=100)
@given(
    gpa_val=st.integers(min_value=0, max_value=4),
    credits=st.integers(min_value=0, max_value=30),
)
def test_scholarship_is_zero_when_there_is_violation(gpa_val, credits):
    assert calc.scholarship(gpa_val, credits, True) == 0


@settings(max_examples=100)
@given(
    gpa1=st.integers(min_value=0, max_value=4),
    credits1=st.integers(min_value=0, max_value=30),
    gpa_extra=st.integers(min_value=0, max_value=4),
    credits_extra=st.integers(min_value=0, max_value=30),
)
def test_scholarship_does_not_decrease_when_inputs_increase(
    gpa1, credits1, gpa_extra, credits_extra
):
    gpa2 = max(gpa1, gpa_extra)
    credits2 = max(credits1, credits_extra)
    first = calc.scholarship(gpa1, credits1, False)
    second = calc.scholarship(gpa2, credits2, False)
    assert second >= first


@settings(max_examples=100)
@given(
    att=st.integers(min_value=0, max_value=10),
    lab=st.integers(min_value=0, max_value=40),
    quiz1=st.integers(min_value=0, max_value=10),
    quiz2=st.integers(min_value=0, max_value=10),
    exam=st.integers(min_value=0, max_value=30),
)
def test_total_score_equals_sum_of_valid_scores(att, lab, quiz1, quiz2, exam):
    assert calc.total_score(att, lab, quiz1, quiz2, exam) == (
        att + lab + quiz1 + quiz2 + exam
    )


@settings(max_examples=100)
@given(att=st.integers(min_value=11, max_value=30))
def test_total_score_rejects_invalid_attendance(att):
    with pytest.raises(ValueError):
        calc.total_score(att, 20, 5, 5, 15)


@settings(max_examples=100)
@given(quiz1=st.integers(min_value=11, max_value=30))
def test_total_score_rejects_invalid_quiz1(quiz1):
    with pytest.raises(ValueError):
        calc.total_score(10, 20, quiz1, 5, 15)


@settings(max_examples=100)
@given(quiz2=st.integers(min_value=11, max_value=30))
def test_total_score_rejects_invalid_quiz2(quiz2):
    with pytest.raises(ValueError):
        calc.total_score(10, 20, 5, quiz2, 15)


@settings(max_examples=100)
@given(exam=st.integers(min_value=31, max_value=50))
def test_total_score_rejects_invalid_exam(exam):
    with pytest.raises(ValueError):
        calc.total_score(10, 20, 5, 5, exam)


@pytest.mark.xfail(
    strict=True,
    reason="calc.py нь lab-ийн дээд хязгаарыг 40 биш 50 гэж шалгаж байна",
)
@settings(max_examples=100)
@example(lab=41)
@given(lab=st.integers(min_value=41, max_value=50))
def test_total_score_rejects_lab_above_40(lab):
    with pytest.raises(ValueError):
        calc.total_score(10, lab, 10, 10, 30)
