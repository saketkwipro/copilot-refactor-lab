"""Small collection of sorting and numerical helper functions."""


def bubble_sort(values):
    """Return a sorted copy of values using the refactored bubble sort.

    Args:
        values: An iterable of comparable values.

    Returns:
        A new list containing the values in ascending order.

    The original iterable is not modified.
    """
    result = list(values)
    unsorted_end = len(result)

    while unsorted_end > 1:
        last_swap = 0

        for i in range(unsorted_end - 1):
            if result[i] > result[i + 1]:
                result[i], result[i + 1] = result[i + 1], result[i]
                last_swap = i + 1

        if last_swap == 0:
            break

        unsorted_end = last_swap

    return result


def sum_of_squares(numbers):
    """Return the sum of the squares of the numbers.

    Args:
        numbers: An iterable of numbers.

    Returns:
        The sum of each number squared.

    This implementation uses a generator expression for a simple calculation.
    """
    return sum(number ** 2 for number in numbers)

