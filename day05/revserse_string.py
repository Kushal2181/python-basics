def rev(word):

    """Returns the reverse of the given string"""

    
    reversed_text = ""

    for char in word:
        reversed_text = char + reversed_text


    return reversed_text

if __name__ == "__main__":

    word = input("Enter a word:")
    print(rev(word))



