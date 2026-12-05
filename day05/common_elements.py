def common_elements(a,b):

    """Returns a list of common elements from both the lists"""

    c = (a & b)

    return c

if __name__ == "__main__":

    a = set(input("Enter a 1st list of elements:").split())
    b = set(input("Enter a 2nd list of elements:").split())

    print(sorted(common_elements(a,b)))






