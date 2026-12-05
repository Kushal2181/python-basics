def word_count(word):

    """Returns the count of the words in the given string"""

    result = {}
    word = word.lower().split()
    for ch in word:

        result[ch] = result.get(ch, 0)+1

    return result


if __name__ == "__main__":

    word = input("Enter a group of words to find how many times each word repeated:")  
    print(word_count(word))

