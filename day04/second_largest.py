def second(a):

   """Takes 5 values as an input to a list and returns the second largest value of them"""

   if len(a)<2:
        return None
   
   smallest = largest = second_largest = a[0]

   for i in a:
       if i > largest:
           largest = i
       elif i < smallest:
           smallest = i

   
   for i in a:
       
       if i > smallest and i < largest:
           second_largest = i  
       elif i < largest and i == smallest:
           second_largest = smallest      
       elif largest == smallest:
           second_largest = None

   return second_largest


if __name__ == "__main__":

    a = list(map(int, input("Enter numbers separated by space: ").split()))
    print(second(a))






