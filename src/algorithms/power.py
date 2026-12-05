from algorithms.errors import InvalidArgumentTypeError, NegativeExponentError


def power_recursion(base: float, exponent: int) -> int | float:
    """рекурсивное быстрое возведение в степень"""

    if type(base) not in (int, float) or type(exponent) is not int:
        raise InvalidArgumentTypeError

    if exponent < 0:
        raise NegativeExponentError

    if exponent == 0:
        return 1

    if exponent % 2 == 0:
        return power_recursion(base, exponent // 2) ** 2

    else:
        return base * power_recursion(base, exponent // 2) ** 2


def power_iterative(base: float, exponent: int) -> int | float:
    """итеративное быстрое возведение в степень"""

    if type(base) not in (int, float) or type(exponent) is not int:
        raise InvalidArgumentTypeError

    if exponent < 0:
        raise NegativeExponentError

    if exponent == 0:
        return 1

    binary_exponent = f"{exponent:b}"
    res: int | float = 1
    current_power = base

    for i in range(len(binary_exponent) - 1, -1, -1):
        if binary_exponent[i] == "1":
            res *= current_power

        if i > 0:
            current_power = current_power**2

    return res
