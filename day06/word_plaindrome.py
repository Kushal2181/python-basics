def rev(word):

    """Returns the reverse of the given string"""

    
    reversed_text = ""

    for char in word:
        reversed_text = char + reversed_text
        reversed_text = reversed_text.replace(" ", "")
        


    return reversed_text == word

if __name__ == "__main__":

    word = input("Enter a word:").lower()
    word = word.replace(" ", "")
    if rev(word):
        print("It is a palindrome")
    else:
        print("It is not a palindrome")

    