"""
Longest Word

Take a sentence as input. Print the longest word in it.
"""

sentence = input("Enter Your Sentence = ")


def check_longest_sentence(sentence):

    split_sentence = sentence.split()

    return max(split_sentence, key=lambda x: len(x))

    """
    2nd Approach ------
    
    longest_count = 0
    longest_word = ""

    for word in split_sentence:

        if len(word) > longest_count:
            longest_count = len(word)
            longest_word = word

    return f"Your longest word is = {longest_word}"
    """


answer = check_longest_sentence(sentence)
print(answer)
