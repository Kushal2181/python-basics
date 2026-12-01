nums = [2,1,3]
nums_2 = []
for i in nums:
    squares = i*i
    nums_2.append(squares)

print(nums_2)

print(sorted(nums))


#Printing first , last and middle two items
a = [5,2,9,1]
print(a[0])
print(a[3])
print(a[1:3])


#using comprehension to print cubes
cubes = [n*n*n for n in range(1,6)]
print(cubes)


#sorting using key by length
fruits = ["pear","fig","banana"]
print(sorted(fruits, key=len))



#using zip to print two lists

names = ["a","b","c"]
scores = [1,2,3]

for name,score in zip(names,scores):
    print(name,score)

print(list(zip(names,scores)))



