def set_ops(a,b):

    """Returns a list of common elements from both the lists"""

    c = (a | b)
    d = (a & b)
    e = (a - b)

    return sorted(c),sorted(d),sorted(e)

if __name__ == "__main__":

    a = set(input("Enter a 1st list of elements:").split())
    b = set(input("Enter a 2nd list of elements:").split())

    print((set_ops(a,b)))






