def char_frequency(word):

    """Returns each character frequency in the given word"""

    counts = {}

    for ch in word:

        counts[ch] = counts.get(ch, 0)+1

    return counts


if __name__ == "__main__":

    word = input("Enter the word:")
    print(char_frequency(word))
