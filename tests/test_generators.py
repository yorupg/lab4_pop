import pytest

from algorithms.constants import (
    DUPLICATES_MAX,
    DUPLICATES_MIN,
    RANDOM_MAX,
    RANDOM_MIN,
    SWAP_PERCENT,
)
from algorithms.errors import InvalidSizeError
from algorithms.generators import (
    generate_duplicates,
    generate_nearly_sorted,
    generate_random,
    generate_reverse,
    generate_sorted,
)


def test_random():
    size = 100
    arr1 = generate_random(42, size)

    assert len(arr1) == size

    for element in arr1:
        assert RANDOM_MIN <= element <= RANDOM_MAX


def test_sorted():
    arr2 = generate_sorted(5)
    expected = [0, 1, 2, 3, 4]

    assert arr2 == expected


def test_reverse():
    arr3 = generate_reverse(5)
    expected = [4, 3, 2, 1, 0]

    assert arr3 == expected


def test_nearly_sorted():
    size = 100
    arr4 = generate_nearly_sorted(42, size)
    expected = generate_sorted(size)

    assert len(arr4) == size
    assert sorted(arr4) == expected

    inversions = 0

    for i in range(size):
        for j in range(i + 1, size):
            if arr4[i] > arr4[j]:
                inversions += 1

    assert inversions <= max(1, size * SWAP_PERCENT // 100)


def test_duplicates():
    size = 100
    arr5 = generate_duplicates(67, size)

    assert len(arr5) == size

    for element in arr5:
        assert DUPLICATES_MIN <= element <= DUPLICATES_MAX

    assert len(set(arr5)) < len(arr5)


def test_random_seed():
    seed = 67
    size = 100
    arr6 = generate_random(seed, size)

    assert arr6 == generate_random(seed, size)


def test_nearly_sorted_seed():
    seed = 67
    size = 100
    arr7 = generate_nearly_sorted(seed, size)

    assert arr7 == generate_nearly_sorted(seed, size)


def test_duplicates_seed():
    seed = 7
    size = 100
    arr8 = generate_duplicates(seed, size)

    assert arr8 == generate_duplicates(seed, size)


def test_empty_arrays():
    expected = []

    assert generate_random(7, 0) == expected
    assert generate_sorted(0) == expected
    assert generate_reverse(0) == expected
    assert generate_nearly_sorted(7, 0) == expected
    assert generate_duplicates(7, 0) == expected


def test_single_element():
    expected = [0]

    assert len(generate_random(52, 1)) == 1
    assert generate_sorted(1) == expected
    assert generate_reverse(1) == expected
    assert generate_nearly_sorted(52, 1) == expected
    assert len(generate_duplicates(52, 1)) == 1


def test_negative_size():
    size = -1

    with pytest.raises(InvalidSizeError):
        generate_random(18, size)

    with pytest.raises(InvalidSizeError):
        generate_sorted(size)

    with pytest.raises(InvalidSizeError):
        generate_reverse(size)

    with pytest.raises(InvalidSizeError):
        generate_nearly_sorted(18, size)

    with pytest.raises(InvalidSizeError):
        generate_duplicates(18, size)
