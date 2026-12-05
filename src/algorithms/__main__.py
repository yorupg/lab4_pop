from algorithms.benchmark import run_benchmark
from algorithms.generators import (
    generate_duplicates,
    generate_nearly_sorted,
    generate_random,
    generate_reverse,
    generate_sorted,
)
from algorithms.power import power_iterative, power_recursion
from algorithms.queue import Queue
from algorithms.quickselect import quickselect
from algorithms.sorting import insertion_sort, merge_sort


def main():
    """демонстрация работы алгоритмов"""

    print("\n1 быстрое возведение в степень")

    base = input("введите основание: ")

    try:
        base = int(base)
    except ValueError:
        base = float(base)

    exponent = int(input("введите степень: "))

    print("рекурсивный результат:", power_recursion(base, exponent))
    print("итеративный результат:", power_iterative(base, exponent))

    print("\n2 сортировки")

    arr = list(map(int, input("введите числа через пробел: ").split()))

    print("исходный массив:", arr)
    print("сортировка вставками:", insertion_sort(arr))
    print("сортировка слиянием:", merge_sort(arr))
    print("массив после сортировок:", arr)

    print("\n3 очередь")

    queue = Queue()

    elements = list(map(int, input("введите элементы очереди через пробел: ").split()))

    for element in elements:
        queue.enqueue(element)

    print("добавлены элементы:", elements)
    print("длина очереди:", len(queue))

    if queue:
        print("первый элемент:", queue.peek())
        print("извлечённый элемент:", queue.dequeue())
        print("длина после извлечения:", len(queue))

    print("очередь не пуста:", bool(queue))

    print("\n4 генераторы массивов")

    seed = int(input("введите seed: "))
    size = int(input("введите размер массива: "))

    print("случайный:", generate_random(seed, size))
    print("отсортированный:", generate_sorted(size))
    print("обратный:", generate_reverse(size))
    print("почти отсортированный:", generate_nearly_sorted(seed, size))
    print("с дубликатами:", generate_duplicates(seed, size))

    print("\n5 quickselect")

    arr2 = list(map(int, input("введите числа через пробел: ").split()))
    k = int(input("введите k: "))

    print("исходный массив:", arr2)
    print("позиция:", k)
    print("k-й наименьший элемент:", quickselect(arr2, k))

    print("\n6 сравнение времени сортировок")

    run_benchmark()

    print("результаты записаны в result.csv")


if __name__ == "__main__":
    main()
