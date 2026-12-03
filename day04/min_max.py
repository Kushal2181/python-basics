def min_max_value(a):

   """Takes 5 values as an input to a list and returns the smallest and largest of them"""
   
   smallest = largest = a[0]

   for i in a:
       if i > largest:
           largest = i
       elif i < smallest:
           smallest = i
       

   return smallest, largest


if __name__ == "__main__":
    
    a = list(map(int, input("Enter numbers separated by space: ").split()))
    print(min_max_value(a))






