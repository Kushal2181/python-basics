#                                  ---------------- STRINGS AND THEIR OPERATIONS -----------------------




from ntpath import join

#storing data(words) in a variable and printing the variable
print("storing data(words) in a variable and printing the variable:\n")
message = 'Hello World'
print(message) 

#printing a variable that is stored in single quotes '' but we have another single quote in data for proper grammer so used \ to make the program understand that the single quote is also part of the words or data 
print("\nprinting a variable that is stored in single quotes '' but we have another single quote in data for proper grammer so used \"\\\" to make the program understand that the single quote is also part of the words or data: ")
message_2nd = 'Kushal\'s world'
print(message_2nd)

#printing a variable stored in between double quotes "" this is an alternative for not using any '\' like above
print("\nprinting a variable stored in between double quotes this is an alternative for not using any '\\' like above:")
message_3rd = "Kushal's world"
print(message_3rd)

#storing multiple lines or sentences in a single variable using triple quotes  and printing it
print("\nstoring multiple lines or sentences in a single variable using triple quotes and printing it:")
message_4th = """The country with most population is India
and the economy of India is steadily growing
by 6-7 percent every year"""
print(message_4th)

#printing the length or no of characters of data that is stored in variable
print("\nprinting the length or no of characters of data that is stored in variable:")
print(len(message_4th))

#IN THE INDEXING PROCESS THE CONSOLE ALWAYS MOVES FROM LEFT TO RIGHT AND 
# THE INDEXING STARTS FROM 0 AND GOES ON TILL THE LAST CHARACTER OF THE DATA IN THE VARIABLE
#printing the element at first position in variable
print("\nprinting the element at first position in variable:")
print(message[0])

#printing the element at 5th position in the variable
print("\nprinting the element at 5th position in the variable:")
print(message[4])

#printing the data that is from 1st postion to 5th position in the variable using range function
print("\n printing the data that is from 1st postion to 5th position in the variable using range function:")
print(message[0:5])

#printing the data using range fun but not specifying the starting point so it assumes it is 0 or first position by default
print("\nprinting the data using range fun but not specifying the starting point so it assumes it is 0 or first position by default:")
print(message[:5])

#printing the data using range fun but not specifying the ending point so it assumes it is until the end or last position by default
print("\n printing the data using range fun but not specifying the ending point so it assumes it is until the end or last position by default:")
print(message[6:])


#Indexing using the negative starting and ending points
print("\nIndexing using the negative starting and ending points:")
print(message[-1:-3])
print(message[-3:-1])
print(message[1:-3])
print(message[3:-1])

#Indexing using step function
print("\nIndexing using step function:")
print(message[0:8:2])

#IF WE WANT THE CONSOLE TO MOVE FROM RIGHT TO LEFT THEN WE NEED TO GIVE A NEGATIVE STEP VALUE IN THE INDEXING PROCESS
#Indexing using negative step function
print("\nIndexing using negative step function:")
print(message[8:0:-1])

#Indexing using negative step function but not specifying the starting point so it assumes it is last position by default
print("\nIndexing using negative step function but not specifying the starting point so it assumes it is last position by default:")
print(message[:0:-1])

#Indexing using negative step function but not specifying the ending point so it assumes it is first position by default
print("\nIndexing using negative step function but not specifying the ending point so it assumes it is first position by default:")
print(message[8::-1])

#Indexing using negative step function but not specifying the starting and ending point so it assumes it is last position and first position by default
print("\nIndexing using negative step function but not specifying the starting and ending point so it assumes it is last position and first position by default:")
print(message[::-1])

#Indexing and print only the last 4 characters of the data stored in the variable
print("\nIndexing and print only the last 4 characters of the data stored in the variable:")
print(message[-4:])

#turning all the data in the variable into lower case characters
print("\nTurning all the data in the variable into lower case characters:")
print(message.lower())

#turning all the data in the variable into upper case characters
print("\nTurning all the data in the variable into upper case characters:")
print(message.upper())

#capitalize a word
print("\nCapitalizing a word:")
print(message.capitalize())

#title-case a sentence
print("\nTitle-casing a sentence:")
sentence = '''himalayas are the tallest mountains in the world'''
new_sentence = sentence.title()
print(f"Title case of the sentence is: {new_sentence}")

#swapping the case of the data stored in the variable
print("\nSwapping the case of the data stored in the variable:")
print(message.swapcase())

#removing the white spaces in the data stored in the variable
message_2nd = '   Hello World   '
print("\nRemoving the white spaces in the data stored in the variable:")
print(message_2nd.strip())

#removing the white spaces in the data stored in the variable but only from the left side
print("\nRemoving the white spaces in the data stored in the variable but only from the left side:")
print(message_2nd.lstrip()) 

#removing the white spaces in the data stored in the variable but only from the right side
print("\nRemoving the white spaces in the data stored in the variable but only from the right side:")
print(message_2nd.rstrip()) 

#counting how many times the specified character or element is repeating in the data in the variable
print("\nCounting how many times the specified character or element is repeating in the data in the variable:")
print(message.count('l'))

#counting how many times the specified word or group of characters is repeating in the data in the variable
print("\nCounting how many times the specified word or group of characters is repeating in the data in the variable:")
apple = "Mango, banana, grapes, Mango, pine, Mango, Mango"
pie = apple.count('Mango')
print(pie)

#finding or locating if the specified word is actually present in the varaible
print("\nFinding or locating if the specified word is actually present in the variable:")
print('Hello' in message)

#finding the index of the specified word in the varaible
print("\nFinding or locating if the specified word is actually present in the variable:")
print(message.find('Hello'))

#finding or locating if the specified word is actually present in the varaible but if it is not present then it will return -1
print("\nFinding or locating if the specified word is actually present in the variable but if it is not present then it will return -1:")
print(message.find('Earth'))

#finding the index of the specified word in the variable
print("\nFinding the index of the specified word in the variable:") 
print(message.index('World'))


#replacing the data stored in the variable with another specified data
print("\nReplacing the data stored in the variable with another specified data:")
message_5th = message.replace('World','Earth')
print(message_5th)

#replacing the data stored in the variable with another specified data but only for the first 2 occurrences
#The number specifies how many times the specified data is to be replaced in the variable
print("\nReplacing the data stored in the variable with another specified data but only for the first 2 occurrences:")
message_5th = apple.replace('Mango','Apple',1)
print(message_5th)

#splitting the data stored in the variable into a list of words using split function
print("\nSplitting the data stored in the variable into a list of words using split function:")
message_6th = message.split()
print(message_6th)
print(message_6th[0])
print(len(message_6th))

#joinning the string which is separated into a list of words using join function
print("\nJoining the string which is separated into a list of words using join function:")
print(" ".join(message_6th))
print("-".join(message_6th))
print(".".join(message_6th))


#adding or joining two variables that have strings or data stored in them "CONCATENATING"
print("\nAdding or joining two variables that have strings or data stored in them 'CONCATENATING':")
greet = 'Hello'
person = 'Mike'
message_6th = greet + ' ' + person + ' welcome'
print(message_6th)

#joining the strings but usong place holders using format function in '{}' we can store the data that is specified in format func
print("\nJoining the strings but using place holders using format function in '{}' we can store the data that is specified in format func:")
message_7th = '{} {} welcome'.format(greet,person)
print(message_7th)


#finding all the methods that are available to use with the specified variable
print("\nFinding all the methods that are available to use with the specified variable:")
print(dir(message))

#printing different data types in the same line
print("\nPrinting different data types in the same line:")
name = "Kushal"
age = 21
height = 5.11
print(name,age,height)
message_8th = (f"Name: {name} Age : {age} Height: {height}")
print(message_8th)
msg= 'Name: {} Age : {} Height: {}'.format(name,age,height)
print(msg)

#performing operations like sum and division
print("\nPerforming operations like sum and division:")
m1= 45
m2= 34
m3= 56
m4= 68
m5= 98
m6= -45
total = m1+m2+m3+m4+m5
print("Sum:",total)
average = total/5
print("Average:",average)
income=40000
expense=25000
savings=income-expense
print("My monthly savings are :",savings)


#finding absolute value and value rounded to nearest digit using func
print("\nFinding absolute value and value rounded to nearest digit using func:")
print(abs(total))
print(round(average))
print(abs(m6))


#finding the types of data using type func
print("\nFinding the types of data using type func:")
print(type(name),type(age),type(height))


#Finding whether different values satisfy the given condition or not using built-in functions
print("\nFinding whether different values satisfy the given data type condition or not using built-in functions:")
print("hello".startswith("he"))
print("hello".endswith("lo"))   
print("123".isdigit())
print("abc".isalpha())
print("a1".isalnum())  






#             ------------------------ DICTIONARIES AND THEIR OPERATIONS -----------------------------


#printing the data using Keys of a dictionary values
Ages = {"Carl":22, "John":31}
print(Ages["John"])

#Changing the data of a key in Dict
Ages["John"] = 25
print(Ages["John"]) 

#Adding a new key and data to a Dict
Ages["Matt"] = 28
print(Ages)

#finding the length of a Dict
print(len(Ages))

#Removing a key and its data form the Dict
del Ages["Carl"]
print(Ages)
print(len(Ages))

#Finding whether the given key is present in Dict or not
print("Adam" in Ages)


#Retreiving a specific key form Dict
print(Ages.get("Mary"))

#Retreiving a specific key from Dict if it does not exist giving it a defaukt value and retreiving it
print(Ages.get("Mary", 29))



#Looping over a Dictionary
ages = {"Asha": 21, "Meera": 30}

for key in ages:                     
    print(key)

for key, value in ages.items():       
    print(key, value)

print(list(ages.keys()), list(ages.values()))



#Counting the frequency of characters in a Dictionary

word = "banana"
counts = {}

for ch in word:

    counts[ch] = counts.get(ch, 0)+1

print(counts)


#grouping

words  = ["Hi","to","cat"]
groups = {}

for w in words:

    if len(w) not in groups:
        groups[len(w)] = []
    groups[len(w)].append(w)

print(groups)



#                     ------------------------- SETS AND THEIR OPERATIONS --------------------------


#The difference between set and dictionary is that sets only have data whereas dictionaries have key and their data

#Printing set, In sets the duplicate values are automatically omitted as they inly store unique elements and doesnt maintain order
s = {1,2,2,3,3,4,4,5,1}
print(s)

#To create an empty set we use set() keyword and not p = {} as it becomes an empty dictionary
p = set()

#Adding data to sets
s.add(9)
print(s)

#Removing data from sets, Here it shows an error if value to be removed does not exist in given set
s.remove(3)
print(s)

#Removing data from sets using discard, Here it does not give an error as we use discard()
s.discard(8)
print(s)


#Finding if a value exists in set or not
print(9 in s)


#Removing duplicate items from a list but order will not be followed as we are using set
print(list(set([3,1,3])))


#Different operations in sets

#UNION OF SETS
a = {1,2,3}
b = {3,4}

print(a | b)

#INTERSECTION OF SETS
print(a & b)


#Removing one set from another the here element common in both set will be removed from 1st set and only first set will be given
print(a - b)


