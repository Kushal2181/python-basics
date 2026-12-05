def is_anagram(word_1,word_2):

    """Returns if the word is anagram or not"""

    result_1 = {}
    result_2 = {}

    for ch in word_1:

        result_1[ch] = result_1.get(ch, 0)+1

    for ab in word_2:

        result_2[ab] = result_2.get(ab, 0)+1


    return result_1==result_2


if __name__ == "__main__":

    word_1 = input("Enter the first word:").lower()
    word_2 = input("Enter the second word:").lower()

    print(is_anagram(word_1,word_2))


