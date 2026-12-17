#  This file was automatically generated using Pynguin.

import pytest
import sys
import calc

calc_ = sys.modules["calc"]


def test_0():
    var_9 = calc_.gpa(scores={False, 1})
    assert var_9 == pytest.approx(0.0, abs=0.01, rel=0.01)


def test_1():
    with pytest.raises(ValueError):
        calc_.gpa(scores={})


def test_2():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"u\xf4\xd3\xab")


def test_3():
    var_9 = calc_.gpa(scores=b"c\x1e")
    assert var_9 == pytest.approx(2.0, abs=0.01, rel=0.01)
    var_29 = calc_.scholarship(gpa_val=var_9, credits=var_9, has_violation=var_9)
    assert var_29 == 0


def test_4():
    with pytest.raises(ValueError):
        calc_.gpa(scores={-420.23})


def test_5():
    var_11 = calc_.total_score
    with pytest.raises(ValueError):
        calc_.scholarship(
            gpa_val=-458.19, credits=calc_.letter_grade, has_violation=var_11
        )


def test_6():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"YO\xff#\xd1\xefuo\x04M\xa5'")


def test_7():
    var_26 = calc_.total_score
    with pytest.raises(ValueError):
        calc_.total_score(
            att=-76.23, lab=var_26, quiz1=var_26, quiz2=var_26, exam=var_26
        )


def test_8():
    var_9 = calc_.gpa(scores=b"c\x1e")
    assert var_9 == pytest.approx(2.0, abs=0.01, rel=0.01)


def test_9():
    with pytest.raises(ValueError):
        calc_.scholarship(
            gpa_val=2821.82,
            credits=b"\x02\xa2q\xd1\x0c\xb8G\xa4\x84\x01\x993",
            has_violation="f5c2FF",
        )


def test_10():
    var_9 = calc_.gpa(scores=b"A")
    assert var_9 == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_74 = calc_.total_score(
        att=var_9, lab=var_9, quiz1=var_9, quiz2=var_9, exam=False
    )
    assert var_74 == pytest.approx(4.0, abs=0.01, rel=0.01)


def test_11():
    var_9 = calc_.gpa(scores=b"c\x1e")
    assert var_9 == pytest.approx(2.0, abs=0.01, rel=0.01)
    var_29 = calc_.scholarship(gpa_val=var_9, credits=var_9, has_violation=var_9)
    assert var_29 == 0
    var_33 = calc_.gpa
    with pytest.raises(ValueError):
        calc_.scholarship(gpa_val=var_9, credits=-3920.96, has_violation=var_33)


def test_12():
    var_9 = calc_.gpa(scores=b"O")
    assert var_9 == pytest.approx(2.0, abs=0.01, rel=0.01)
    var_29 = calc_.scholarship(gpa_val=var_9, credits=var_9, has_violation=None)
    assert var_29 == 0


def test_13():
    var_26 = calc_.total_score
    with pytest.raises(ValueError):
        calc_.total_score(att=1090.67, lab={}, quiz1=str, quiz2=var_26, exam=var_26)


def test_14():
    var_26 = calc_.total_score
    with pytest.raises(ValueError):
        calc_.total_score(
            att=False, lab=1650.27, quiz1=var_26, quiz2=-2436.42, exam=var_26
        )


def test_15():
    var_9 = calc_.gpa(scores=(False, 60))
    assert var_9 == pytest.approx(0.5, abs=0.01, rel=0.01)
    var_29 = calc_.scholarship(gpa_val=var_9, credits=var_9, has_violation=var_9)
    assert var_29 == 0


def test_16():
    var_9 = calc_.gpa(scores=(False, 60))
    assert var_9 == pytest.approx(0.5, abs=0.01, rel=0.01)
    var_29 = calc_.scholarship(gpa_val=var_9, credits=var_9, has_violation=None)
    assert var_29 == 0


def test_17():
    var_9 = calc_.gpa(scores=(False, 60))
    assert var_9 == pytest.approx(0.5, abs=0.01, rel=0.01)
    var_29 = calc_.scholarship(gpa_val=var_9, credits=var_9, has_violation=None)
    assert var_29 == 0
    with pytest.raises(ValueError):
        calc_.total_score(att=var_29, lab=-7, quiz1="TBnGe", quiz2=-460.34, exam=var_9)


def test_18():
    var_9 = calc_.gpa(scores=(False, 60))
    assert var_9 == pytest.approx(0.5, abs=0.01, rel=0.01)
    with pytest.raises(ValueError):
        calc_.total_score(att=var_9, lab=var_9, quiz1=-3175, quiz2=var_9, exam=var_9)


def test_19():
    var_9 = 3.8
    var_92 = calc_.scholarship(gpa_val=var_9, credits=var_9, has_violation=None)
    assert var_92 == 50
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_9,
            lab=var_92,
            quiz1=var_92,
            quiz2=complex(88.78, 1373.1491),
            exam=var_92,
        )


def test_20():
    var_9 = 3.8
    var_92 = calc_.scholarship(gpa_val=var_9, credits=var_9, has_violation=None)
    assert var_92 == 50


def test_21():
    var_9 = calc_.gpa(scores=b"A")
    assert var_9 == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_74 = calc_.total_score(
        att=var_9, lab=var_9, quiz1=var_9, quiz2=var_9, exam=False
    )
    assert var_74 == pytest.approx(4.0, abs=0.01, rel=0.01)
    var_80 = calc_.scholarship(gpa_val=var_9, credits=var_74, has_violation=var_9)
    assert var_80 == 0
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_74, lab=var_80, quiz1=var_80, quiz2=-3351, exam=var_74
        )


def test_22():
    var_9 = calc_.gpa(scores=b"A")
    assert var_9 == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_74 = calc_.total_score(
        att=var_9, lab=var_9, quiz1=var_9, quiz2=var_9, exam=var_9
    )
    assert var_74 == pytest.approx(5.0, abs=0.01, rel=0.01)
    with pytest.raises(ValueError):
        calc_.total_score(att=var_9, lab=var_9, quiz1=var_9, quiz2=var_9, exam=-963.31)


def test_23():
    var_9 = 3.8
    var_92 = calc_.scholarship(gpa_val=var_9, credits=var_9, has_violation=None)
    assert var_92 == 50
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_9, lab=True, quiz1=var_9, quiz2=var_92, exam=calc_.scholarship
        )


def test_24():
    var_9 = 3.99999999999
    var_128 = calc_.total_score(
        att=var_9, lab=var_9, quiz1=var_9, quiz2=var_9, exam=var_9
    )
    assert var_128 == pytest.approx(19.99999999995, abs=0.01, rel=0.01)
    var_129 = calc_.scholarship(gpa_val=var_9, credits=var_128, has_violation=None)
    assert var_129 == 100
    var_130 = calc_.gpa
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_128, lab={-2400}, quiz1=var_130, quiz2=var_130, exam=var_130
        )


def test_25():
    var_9 = 3.99999999999
    var_129 = calc_.scholarship(gpa_val=var_9, credits=var_9, has_violation=None)
    assert var_129 == 50
    with pytest.raises(ValueError):
        calc_.total_score(
            att=False, lab=var_129, quiz1=False, quiz2=var_9, exam=var_129
        )


def test_26():
    var_9 = 94.57
    var_159 = calc_.scholarship(gpa_val=3.4, credits=var_9, has_violation="")
    assert var_159 == 70
    with pytest.raises(ValueError):
        calc_.scholarship(gpa_val=var_9, credits=var_9, has_violation=None)
