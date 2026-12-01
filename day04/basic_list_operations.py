#Lists
print("Lists")
numbers = [1,2,3,4,5]
print(numbers)


#Tuple
print("\nTuple")
numbers = (1,2,3,4,5)
print(numbers)

#Indexing in lists
print("\nIndexing in lists")
#Here for the third command output is error beacuse in the list length is only 0-5 but we asked element at 7th place which doesnt exist
numbers = [10,20,30,40,50]
print(numbers[0])
print(numbers[3])
"print(numbers[7]) "


#Indexing in tuple
print("\nIndexing in tuple")
#Here for the third command output is error beacuse in the list length is only 0-5 but we asked element at 7th place which doesnt exist
numbers = (10,20,30,40,50)
print(numbers[0])
print(numbers[3])
"print(numbers[7]) "

#negative Indexing in lists
print("\nnegative Indexing in lists")
numbers = [10,20,30,40,50]
print(numbers[-1])
print(numbers[-3])
"print(numbers[7]) "


#negative Indexing in tuple
print("\nnegative Indexing in tuple")
numbers = (10,20,30,40,50)
print(numbers[-1])
print(numbers[-3])
"print(numbers[7]) "


#Slicing and extracting a portion of list or a tuple
print("\nSlicing and extracting a portion of list or a tuple")
numbers = [10, 20, 30, 40, 50, 60]

print(numbers[1:3])
print(numbers[:3])    
print(numbers[2:])    
print(numbers[:])     
print(numbers[1:4:2])
print(numbers[::2])   
print(numbers[::-1])  


numbers = (10, 20, 30, 40, 50, 60)

print(numbers[1:3])
print(numbers[:3])    
print(numbers[2:])    
print(numbers[:])     
print(numbers[1:4:2])
print(numbers[::2])   
print(numbers[::-1])  


#List methods - append()  
print("\nList methods - append()")
numbers = [10,20,30,40,50]
numbers.append(70)
print(numbers)


#adding a list inside a list using append()
print("\nadding a list inside a list using append()")
numbers = [10,20,30,40,50]
numbers.append([70,80])
print(numbers)


#List methods - pop()
print("\nList methods - pop()")
numbers = [10,20,30,40,50]
new = numbers.pop()
print(numbers)
print(new)


numbers = [10,20,30,40,50]
new = numbers.pop(3)
print(numbers)
print(new)


#List methods - sort() for ascending order
print("\nList methods - sort() for ascending order")
numbers = [20,10,30,50,40]
new = numbers.sort()
print(numbers)
print(new)


#List methods - sort() for ascending order
print("\nList methods - sort() for descending order")
numbers = [20,10,30,50,40]
new = numbers.sort(reverse = True)
print(numbers)
print(new)


#printing the sorted list
print("\nprinting the sorted list")
numbers = [40, 10, 30, 20]

sorted_numbers = sorted(numbers)
print(numbers)         
print(sorted_numbers)


#creating a reference to a list
print("\ncreating a reference to a list")
#Here a nd b has same ouputs because they both are like pointers pointing to one single list, Another list does not exist here
a = [10,20,30]
b = a

b.append(40)
print(a)
print(b)


#creating a copy of a list
print("\ncreating a copy of a list")
#Here a nd b are not pointing to same list because a has a separate list and b has a separate list so operatio happened only on one list
#Because when we made a copy of a and stored it in b now both a and b have spearate lists with no connection to each other
a = [10,20,30]
b = a.copy()

b.append(40)
print(a)
print(b)


#Shallow copies
print("\nShallow copies")
a = [[1, 2], [3, 4]]
b = a.copy()

b.append([5, 6])
b[0].append(99)

print(a)
print(b)

