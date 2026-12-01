def position_of_target(nums, target):

    """Return the positions wherever the target value is present """


    result = []

    for i,n in enumerate(nums):

        if n == target:

            result.append(i)

    return result


if __name__ == "__main__":

    nums = list(map(int, input("Enter the values of the list with atleast 1 value repeating multiple times:").split()))
    target = int(input("Enter a value from the the list you have given above to find its position's in the list:"))

    print(position_of_target(nums,target))

