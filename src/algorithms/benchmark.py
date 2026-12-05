import csv
import time

from algorithms.constants import (
    BENCHMARK_FILENAME,
    BENCHMARK_REPEATS,
    BENCHMARK_SIZES,
    DEFAULT_SEED,
)
from algorithms.errors import InvalidRepeatsError
from algorithms.generators import (
    generate_duplicates,
    generate_nearly_sorted,
    generate_random,
    generate_reverse,
    generate_sorted,
)
from algorithms.sorting import insertion_sort, merge_sort

generators_with_seed = {
    "random": generate_random,
    "nearly": generate_nearly_sorted,
    "duplicates": generate_duplicates,
}

generators_without_seed = {"sorted": generate_sorted, "reverse": generate_reverse}


def measure_time(numbers: list[int], sorting) -> float:
    """измерение времени выполнения сортировки"""
    nums = numbers.copy()

    start = time.perf_counter()

    sorting(nums)

    end = time.perf_counter()
    res = end - start

    return res


def measure_average_time(numbers: list[int], sorting, repeats: int) -> float:
    """подсчёт среднего времени выполнения сортировки"""
    if repeats <= 0:
        raise InvalidRepeatsError

    res = []

    for i in range(repeats):
        res.append(measure_time(numbers, sorting))

    return sum(res) / repeats


def run_benchmark() -> None:
    """запуск проверки скорости сортировок"""
    sizes = BENCHMARK_SIZES
    seed = DEFAULT_SEED

    res = []

    for size in sizes:
        for generator, operation in generators_with_seed.items():
            nums_with_seed = operation(seed, size)

            res1 = measure_average_time(
                nums_with_seed, insertion_sort, BENCHMARK_REPEATS
            )
            res2 = measure_average_time(nums_with_seed, merge_sort, BENCHMARK_REPEATS)

            res.append([generator, size, res1, res2])

        for generator, operation_without_seed in generators_without_seed.items():
            nums_without_seed = operation_without_seed(size)

            res3 = measure_average_time(
                nums_without_seed, insertion_sort, BENCHMARK_REPEATS
            )
            res4 = measure_average_time(
                nums_without_seed, merge_sort, BENCHMARK_REPEATS
            )

            res.append([generator, size, res3, res4])

    with open(BENCHMARK_FILENAME, "w", encoding="utf-8", newline="") as file:
        writer = csv.writer(file)

        writer.writerow(["generator", "size", "insertion_sort", "merge_sort"])
        writer.writerows(res)
