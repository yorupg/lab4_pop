import random

from algorithms.constants import (
    DUPLICATES_MAX,
    DUPLICATES_MIN,
    RANDOM_MAX,
    RANDOM_MIN,
    SWAP_PERCENT,
)
from algorithms.errors import InvalidSizeError


def generate_random(seed: int, size: int) -> list[int]:
    """генерация списка случайных чисел"""
    if size < 0:
        raise InvalidSizeError

    rnd = random.Random(seed)

    res = [rnd.randint(RANDOM_MIN, RANDOM_MAX) for i in range(size)]

    return res


def generate_sorted(size: int) -> list[int]:
    """генерация отсортированного по возрастанию списка последовательных чисел"""
    if size < 0:
        raise InvalidSizeError

    res = list(range(size))

    return res


def generate_reverse(size: int) -> list[int]:
    """генерация отсортированного по убыванию списка последовательных чисел"""
    if size < 0:
        raise InvalidSizeError

    res = list(range(size - 1, -1, -1))

    return res


def generate_nearly_sorted(seed: int, size: int) -> list[int]:
    """генерация почти отсортированного списка чисел"""
    if size < 0:
        raise InvalidSizeError

    res = generate_sorted(size)

    if size == 0 or size == 1:
        return res

    swap_count = max(1, size * SWAP_PERCENT // 100)

    rnd = random.Random(seed)
    swap_index = [rnd.randint(1, size - 1) for i in range(swap_count)]

    for index in swap_index:
        temp = res[index - 1]
        res[index - 1] = res[index]
        res[index] = temp

    return res


def generate_duplicates(seed: int, size: int) -> list[int]:
    """генерация списка повторяющихся чисел от 0 до 5"""
    if size < 0:
        raise InvalidSizeError

    rnd = random.Random(seed)

    res = [rnd.randint(DUPLICATES_MIN, DUPLICATES_MAX) for i in range(size)]

    return res
