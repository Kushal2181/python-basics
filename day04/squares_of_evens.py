def squares_of_even_num(nums):

    """Gives the squares of even values of the list"""

    result = [n*n for n in nums if n%2==0]

    return result


if __name__ == "__main__":

    nums = list(map(int, input("Enter the values of the list:").split()))
    print(squares_of_even_num(nums))


#how the list comprehension is built
"""
 A. what goes into the list	      :    n * n * n
 B. the loop	                  :    for n in nums
 C. the condition (optional)	  :    if n % 2 == 1

 result = [n*n for n in nums if n%2==0]
 
"""



