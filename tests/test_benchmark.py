import pytest

from algorithms.benchmark import measure_average_time, measure_time
from algorithms.errors import InvalidRepeatsError
from algorithms.sorting import insertion_sort


def test_measure_time():
    arr1 = [5, 3, 1, 4, 2]

    res = measure_time(arr1, insertion_sort)

    assert type(res) is float
    assert res >= 0


def test_average_time():
    arr2 = [4, 2, 1, 3]

    res = measure_average_time(arr2, insertion_sort, 5)

    assert type(res) is float
    assert res >= 0


def test_invalid_repeats():
    arr3 = [3, 1, 2]

    with pytest.raises(InvalidRepeatsError):
        measure_average_time(arr3, insertion_sort, 0)

    with pytest.raises(InvalidRepeatsError):
        measure_average_time(arr3, insertion_sort, -1)
