def rotate_list(nums):
    """Shifts the list towards right side by a given value"""

    i = 1
    result = []

    if len(nums) == 0:
        return result
    
    else:
        while i <= len(nums):
            a = len(nums)-i
            i = i+1
            result.append(nums[a])

    return result


    
if __name__ == "__main__":

    nums = list(map(int, input("Enter the elements of the list separated by space:").split()))
    
    print(rotate_list(nums))

