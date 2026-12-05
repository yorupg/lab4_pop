import pytest

from algorithms.errors import InvalidArgumentTypeError, NegativeExponentError
from algorithms.power import power_iterative, power_recursion


def test_even_exponent():
    assert power_recursion(2, 4) == 16

    assert power_iterative(2, 4) == 16


def test_odd_exponent():
    assert power_recursion(2, 5) == 32

    assert power_iterative(2, 5) == 32


def test_zero_exponent():
    assert power_recursion(5, 0) == 1

    assert power_iterative(5, 0) == 1


def test_first_exponent():
    assert power_recursion(7, 1) == 7

    assert power_iterative(7, 1) == 7


def test_zero_base():
    assert power_recursion(0, 5) == 0

    assert power_iterative(0, 5) == 0


def test_negative_base_even_exponent():
    assert power_recursion(-2, 4) == 16

    assert power_iterative(-2, 4) == 16


def test_negative_base_odd_exponent():
    assert power_recursion(-2, 3) == -8

    assert power_iterative(-2, 3) == -8


def test_float_base():
    assert power_recursion(2.5, 3) == 15.625

    assert power_iterative(2.5, 3) == 15.625


def test_negative_float_base():
    assert power_recursion(-1.5, 3) == -3.375

    assert power_iterative(-1.5, 3) == -3.375


def test_negative_exponent():
    with pytest.raises(NegativeExponentError):
        power_recursion(2, -1)

    with pytest.raises(NegativeExponentError):
        power_iterative(2, -1)


def test_invalid_base():
    with pytest.raises(InvalidArgumentTypeError):
        power_recursion("2", 3)

    with pytest.raises(InvalidArgumentTypeError):
        power_iterative("2", 3)


def test_invalid_exponent():
    with pytest.raises(InvalidArgumentTypeError):
        power_recursion(2, 3.5)

    with pytest.raises(InvalidArgumentTypeError):
        power_iterative(2, 3.5)


def test_zero_base_zero_exponent():
    assert power_recursion(0, 0) == 1
    assert power_iterative(0, 0) == 1


def test_one_base():
    assert power_recursion(1, 1000) == 1
    assert power_iterative(1, 1000) == 1


def test_large_exponent():
    base = 2
    exponent = 100
    expected = base**exponent

    assert power_recursion(base, exponent) == expected
    assert power_iterative(base, exponent) == expected


def test_small_float_base():
    expected = 0.0625

    assert power_recursion(0.5, 4) == expected
    assert power_iterative(0.5, 4) == expected


def test_float_zero_exponent():
    assert power_recursion(2.5, 0) == 1
    assert power_iterative(2.5, 0) == 1


def test_bool_base():
    with pytest.raises(InvalidArgumentTypeError):
        power_recursion(True, 3)

    with pytest.raises(InvalidArgumentTypeError):
        power_iterative(True, 3)


def test_bool_exponent():
    with pytest.raises(InvalidArgumentTypeError):
        power_recursion(2, True)

    with pytest.raises(InvalidArgumentTypeError):
        power_iterative(2, True)
