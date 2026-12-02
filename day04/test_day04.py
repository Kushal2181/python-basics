from second_largest import second_largest
from rotate_list import rotate_list
from remove_duplicates import remove_duplicates


def test_second_largest():
    assert second_largest([4, 9, 2, 7]) == 7
    assert second_largest([5, 5, 5]) is None
    assert second_largest([9, 9, 8]) == 8


def test_rotate_list():
    assert rotate_list([1, 2, 3, 4, 5], 2) == [4, 5, 1, 2, 3]
    assert rotate_list([1, 2, 3], 0) == [1, 2, 3]
    assert rotate_list([1, 2, 3], 4) == [3, 1, 2]


def test_remove_duplicates():
    assert remove_duplicates([1, 2, 2, 3, 1]) == [1, 2, 3]
    assert remove_duplicates([]) == []

    