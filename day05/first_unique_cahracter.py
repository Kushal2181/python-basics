def first_unique_char(word):

    """Returns the position of first unique character, or None"""

    counts = {}

    for ch in word:

        counts[ch] = counts.get(ch, 0)+1

    for i,ch in enumerate(word):

        if counts[ch] == 1:
            return i
            
    return None

    


if __name__ == "__main__":

    word = input("Enter the word:")
    print(first_unique_char(word))

