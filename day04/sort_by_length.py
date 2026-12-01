def sorted_by_length(fruits):

    """Sorts the words in the list by the order of their length"""

    return sorted(fruits, key=len)


if __name__ == "__main__":

    fruits = input("Enter the names of fruits which have different no of letters:").split()
    print(sorted_by_length(fruits))
    print(fruits)


