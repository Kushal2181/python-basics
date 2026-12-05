def group_by_length(words):

    """Returns a the words with similar length sorted in lists respective to their lengths"""

    result = {}

    for w in words:

        if len(w) not in result:

            result[len(w)] = []

        result[len(w)].append(w)

    return result

if __name__ == "__main__":

    words = input("Enter a group of words to sort them by their lengths:").lower().split()
    print(group_by_length(words))

