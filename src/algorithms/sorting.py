from algorithms.errors import InvalidArgumentTypeError


def insertion_sort(nums: list[int | float]) -> list[int | float]:
    """сортировка методом вставок в уже отсортированный список"""

    if type(nums) is not list:
        raise InvalidArgumentTypeError

    if nums == []:
        return []
    res = []

    for num in nums:
        if type(num) not in (int, float):
            raise InvalidArgumentTypeError

        res.append(num)

        for i in range(len(res) - 2, -1, -1):
            if num < res[i]:
                current_num = res[i]
                res[i] = num
                res[i + 1] = current_num

            elif num >= res[i]:
                break

    return res


def merge(left: list[int | float], right: list[int | float]) -> list[int | float]:
    """слияние отсортированных частей исходного списка"""

    res = []

    left_index = 0
    right_index = 0

    while left_index < len(left) and right_index < len(right):
        if left[left_index] <= right[right_index]:
            res.append(left[left_index])
            left_index += 1
        else:
            res.append(right[right_index])
            right_index += 1

    if left_index >= len(left):
        for i in range(right_index, len(right)):
            res.append(right[i])
    else:
        for i in range(left_index, len(left)):
            res.append(left[i])

    return res


def merge_sort(nums: list[int | float]) -> list[int | float]:
    """рекурсивная сортировка"""

    if type(nums) is not list:
        raise InvalidArgumentTypeError

    if len(nums) > 1:
        k = len(nums) // 2

        left = nums[:k]
        right = nums[k:]

        left = merge_sort(left)
        right = merge_sort(right)

        res = merge(left, right)

    elif len(nums) == 1:
        if type(nums[0]) not in (int, float):
            raise InvalidArgumentTypeError

        res = nums.copy()
        return res

    else:
        res = nums.copy()
        return res

    return res
