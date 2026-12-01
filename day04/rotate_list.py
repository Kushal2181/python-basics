def rotate_list(nums, k):
    """Shifts the list towards right side by a given value"""

    a = 0

    if len(nums) == 0:
        return None
    else:
        a = len(nums)-k

    return nums[a:]+nums[:a]

if __name__ == "__main__":

    nums = list(map(int, input("Enter the elements of the list separated by space:").split()))
    k = int(input("Enter by what range the list should rotate:"))

    print(rotate_list(nums,k))

