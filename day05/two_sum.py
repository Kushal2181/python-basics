def two_sum(nums, target):

    """Return [i, j], the indices of two different items that add up to target, or None."""
    
    seen = {}                              
    for i, n in enumerate(nums):
        complement = target - n           
        if complement in seen:             
            return [seen[complement],i]            
        seen[n] = i                  
    return None                            



if __name__ == "__main__":

    nums = list(map(int, input("Enter numbers separated by spaces: ").split()))
    target = int(input("Enter a target: "))

    print(two_sum(nums,target))


