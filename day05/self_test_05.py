#Count how many times each letter appears in "mississippi" using a dictionary.
def frequency(word):

    """Returns the frequnecy of each character in the word"""

    result = {}

    for ch in word:

        result[ch] = result.get(ch, 0)+1

    return result


if __name__ == "__main__":

    word = input("Enter a word:")
    print(frequency(word))



#Turn "the cat and the dog" into a list of words, then into a set of unique words.
def count(names):

    """Returns the words as a list and a set of unique words"""

    a = names.split()

    b = set(a)


    return a,b

if __name__ == "__main__":

    names = input("Enter words seperated by spaces")
    print(count(names))



#Use .get to read a missing key without crashing.
noun = {"adam":21, "Eve":22, "Max":23}
print(noun.get("John", 0))


#Given a = {1, 2, 3} and b = {2, 3, 4}, print the union, intersection and difference.
c = {1,2,3}
d = {2,3,4}

print(c | d)
print(c & d)
print(c - d)


#Explain in one line why s.lower() alone doesn't change s.

"""The .lower() function doesnt itself do anything we need to store it in a variable to do something with it"""


#Storing the words with similar lengths in a corresponding list by creating a key in the order of their lengths
words = ["hi", "to", "cat"]
groups = {}
for w in words:
    if len(w) not in groups:
        groups[len(w)] = []          
    groups[len(w)].append(w)
print(groups)    




       

