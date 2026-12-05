import random

from algorithms.errors import InvalidValueError


def quickselect(nums: list[int], k: int) -> int:
    """поиск к-го наименьшего элемента списка"""

    if k <= 0 or k > len(nums):
        raise InvalidValueError

    pivot = random.choice(nums)

    left = []
    right = []
    equal = []

    for num in nums:
        if num == pivot:
            equal.append(num)

        elif num < pivot:
            left.append(num)

        else:
            right.append(num)

    if k <= len(left):
        return quickselect(left, k)

    elif k <= len(left) + len(equal):
        return equal[0]

    else:
        return quickselect(right, k - len(equal) - len(left))
