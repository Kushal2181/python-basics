def vowels_count(word):

    """Returns the number of vowels in the given string"""

    vowels = word.count('a')+word.count('e')+word.count('i')+word.count('o')+word.count('u')


    return vowels


if __name__ == "__main__":

    word = input("Enter a word to count the number of vowels:").lower()
    print(vowels_count(word))


