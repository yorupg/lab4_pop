import pytest

from algorithms.errors import InvalidArgumentTypeError
from algorithms.sorting import insertion_sort, merge_sort


def test_empty_list():
    arr1 = []
    expected = []

    assert insertion_sort(arr1) == expected
    assert merge_sort(arr1) == expected


def test_single_element():
    arr2 = [5]
    expected = [5]

    assert insertion_sort(arr2) == expected
    assert merge_sort(arr2) == expected


def test_sorted_list():
    arr3 = [1, 2, 3, 4]
    expected = arr3.copy()

    assert insertion_sort(arr3) == expected
    assert merge_sort(arr3) == expected


def test_reverse_list():
    arr4 = [4, 3, 2, 1]
    expected = [1, 2, 3, 4]

    assert insertion_sort(arr4) == expected
    assert merge_sort(arr4) == expected


def test_duplicates():
    arr5 = [3, 1, 3, 2, 1]
    expected = [1, 1, 2, 3, 3]

    assert insertion_sort(arr5) == expected
    assert merge_sort(arr5) == expected


def test_negative_numbers():
    arr6 = [-3, 2, -1, 0]
    expected = [-3, -1, 0, 2]

    assert insertion_sort(arr6) == expected
    assert merge_sort(arr6) == expected


def test_unsorted_list():
    arr7 = [7, 2, 9, 1, 4]
    expected = [1, 2, 4, 7, 9]

    assert insertion_sort(arr7) == expected
    assert merge_sort(arr7) == expected


def test_original_list_unchanged():
    arr8 = [3, 1, 2]
    expected = arr8.copy()

    insertion_sort(arr8)
    assert arr8 == expected

    merge_sort(arr8)
    assert arr8 == expected


def test_invalid_list():
    arr9 = "123"

    with pytest.raises(InvalidArgumentTypeError):
        insertion_sort(arr9)

    with pytest.raises(InvalidArgumentTypeError):
        merge_sort(arr9)


def test_invalid_element():
    arr10 = [1, "2", 3]

    with pytest.raises(InvalidArgumentTypeError):
        insertion_sort(arr10)

    with pytest.raises(InvalidArgumentTypeError):
        merge_sort(arr10)


def test_equal_elements():
    arr11 = [5, 5, 5, 5]
    expected = arr11.copy()

    assert insertion_sort(arr11) == expected
    assert merge_sort(arr11) == expected


def test_only_negative_numbers():
    arr12 = [-2, -7, -1, -5]
    expected = [-7, -5, -2, -1]

    assert insertion_sort(arr12) == expected
    assert merge_sort(arr12) == expected


def test_two_elements():
    arr13 = [2, 1]
    expected = [1, 2]

    assert insertion_sort(arr13) == expected
    assert merge_sort(arr13) == expected


def test_large_numbers():
    arr14 = [10**20, 1, -(10**20)]
    expected = [-(10**20), 1, 10**20]

    assert insertion_sort(arr14) == expected
    assert merge_sort(arr14) == expected


def test_float_elements():
    arr15 = [2.5, -1.7, 0.3]
    expected = [-1.7, 0.3, 2.5]

    assert insertion_sort(arr15) == expected
    assert merge_sort(arr15) == expected


def test_mixed_numbers():
    arr16 = [3, 1.5, -2, 0.5]
    expected = [-2, 0.5, 1.5, 3]

    assert insertion_sort(arr16) == expected
    assert merge_sort(arr16) == expected


def test_bool_elements():
    arr17 = [1, True, 3]

    with pytest.raises(InvalidArgumentTypeError):
        insertion_sort(arr17)

    with pytest.raises(InvalidArgumentTypeError):
        merge_sort(arr17)
