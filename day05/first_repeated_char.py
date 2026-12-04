def first_repeated_char(word):

    """Return the first character that appears a second time, or None"""

    counts = {}

    for ch in word:

        counts[ch] = counts.get(ch, 0)+1

        if counts[ch] > 1:

            return ch

    return None

    


if __name__ == "__main__":

    word = input("Enter the word:")
    print(first_repeated_char(word))

