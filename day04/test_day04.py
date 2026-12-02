from second_largest import second
from rotate_list import shift_list
from remove_duplicates import remove_dupes


def test_second_largest():
    assert second([4, 9, 2, 7]) == 7
    assert second([5, 5, 5]) is None
    assert second([9, 9, 8]) == 8


def test_rotate_list():
    assert shift_list([1, 2, 3, 4, 5], 2) == [4, 5, 1, 2, 3]
    assert shift_list([1, 2, 3], 0) == [1, 2, 3]
    assert shift_list([1, 2, 3], 4) == [3, 1, 2]


def test_remove_duplicates():
    assert remove_dupes([1, 2, 2, 3, 1]) == [1, 2, 3]
    assert remove_dupes([]) == []

