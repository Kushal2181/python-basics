def count_even_odd_nums(nums):
    """Counts the no of even and odd numbers in the given list"""

    i = 0
    ctr_1 = 0
    ctr_2 = 0

    while i < len(nums):

        if nums[i]%2 == 0:
            ctr_1 = ctr_1 + 1
            
        else:
            ctr_2 = ctr_2 + 1

        i = i+1

    return ctr_1, ctr_2


if __name__ == "__main__":

    nums = list(map(int, input("Enter the values of the list:").split()))
    print(count_even_odd_nums(nums))

