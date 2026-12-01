def remove_duplicates(a):
    """Removes the duplicates from the list and gives a list without any duplicates"""

    result = []
    seen = []

    for i in a:
        if i not in seen:
            result.append(i)
            seen.append(i)

    return result

if __name__ == "__main__":

    a = list(map(int, input("Enter numbers separated by space: ").split()))
    print(remove_duplicates(a))
        






