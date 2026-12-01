def merged_list(a, b):
    """Returns a sorted list by merging two sorted lists"""

    i=0
    j=0
    result = []

    while i< len(a) and j< len(b):

        if a[i] <= b[j]:
            result.append(a[i])
            i= i+1

        else:
            result.append(b[j])
            j= j+1


    result.extend(a[i:])
    result.extend(b[j:])

    return result
    

if __name__ == "__main__":

    a = list(map(int, input("Enter the values of first list in sorted order:").split()))
    b = list(map(int, input("Enter the values of second list in sorted order:").split()))

    print(merged_list(a,b))