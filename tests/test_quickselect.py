import pytest

from algorithms.errors import InvalidValueError
from algorithms.quickselect import quickselect


def test_quickselect():
    arr1 = [7, 2, 9, 1, 4]

    assert quickselect(arr1, 3) == 4


def test_min_element():
    arr2 = [5, 3, 1, 4]

    assert quickselect(arr2, 1) == 1


def test_max_element():
    arr3 = [5, 3, 1, 4]

    assert quickselect(arr3, len(arr3)) == 5


def test_single_element():
    arr4 = [7]

    assert quickselect(arr4, 1) == 7


def test_duplicates():
    arr5 = [3, 1, 3, 2, 1]

    assert quickselect(arr5, 2) == 1


def test_negative_numbers():
    arr6 = [-5, 3, -2, 0]

    assert quickselect(arr6, 2) == -2


def test_equal_elements():
    arr7 = [5, 5, 5, 5]

    assert quickselect(arr7, 3) == 5


def test_empty_list():
    arr8 = []

    with pytest.raises(InvalidValueError):
        quickselect(arr8, 1)


def test_invalid_k():
    arr9 = [1, 2, 3]

    with pytest.raises(InvalidValueError):
        quickselect(arr9, 0)

    with pytest.raises(InvalidValueError):
        quickselect(arr9, -1)

    with pytest.raises(InvalidValueError):
        quickselect(arr9, len(arr9) + 1)


def test_sorted_list():
    arr11 = [1, 2, 3, 4, 5]

    assert quickselect(arr11, 3) == 3


def test_all_positions():
    arr12 = [7, 2, 9, 1, 4]
    expected = [1, 2, 4, 7, 9]

    for k in range(1, len(arr12) + 1):
        assert quickselect(arr12, k) == expected[k - 1]
