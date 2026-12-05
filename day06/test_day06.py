from is_palindrome import is_palindrome
from is_anagram import is_anagram
from char_frequency import char_frequency
from first_repeated_char import first_repeated_char
from word_count import word_count


def test_is_palindrome():
    assert is_palindrome("Racecar") is True
    assert is_palindrome("A man a plan a canal Panama") is True
    assert is_palindrome("hello") is False
    assert is_palindrome("") is True


def test_is_anagram():
    assert is_anagram("listen", "silent") is True
    assert is_anagram("abc", "abd") is False
    assert is_anagram("a", "aa") is False


def test_char_frequency():
    assert char_frequency("banana") == {"b": 1, "a": 3, "n": 2}
    assert char_frequency("") == {}


def test_first_repeated_char():
    assert first_repeated_char("abcba") == "b"
    assert first_repeated_char("abc") is None
    assert first_repeated_char("aabb") == "a"


def test_word_count():
    assert word_count("the cat the dog") == {"the": 2, "cat": 1, "dog": 1}
    assert word_count("Hi hi HI") == {"hi": 3}
    assert word_count("") == {}


