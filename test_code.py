import pytest

from main import bubble_sort, sum_of_squares


@pytest.mark.parametrize(
    ("values", "expected"),
    [
        ([64, 34, 25, 12, 22, 11, 90], [11, 12, 22, 25, 34, 64, 90]),
        ([3, 2, 1], [1, 2, 3]),
        ([1, 1, 2, 1], [1, 1, 1, 2]),
        ([1, 2, 3], [1, 2, 3]),
        ([], []),
    ],
)
def test_bubble_sort(values, expected):
    assert bubble_sort(values) == expected


def test_bubble_sort_accepts_iterables_and_does_not_modify_input():
    values = (5, 1, 4)

    result = bubble_sort(values)

    assert result == [1, 4, 5]
    assert values == (5, 1, 4)


@pytest.mark.parametrize(
    ("numbers", "expected"),
    [
        ([1, 2, 3], 14),
        ([0, 4, -2], 20),
        ([], 0),
    ],
)
def test_sum_of_squares(numbers, expected):
    assert sum_of_squares(numbers) == expected


def test_sum_of_squares_accepts_generator():
    numbers = (number for number in range(4))

    assert sum_of_squares(numbers) == 14
