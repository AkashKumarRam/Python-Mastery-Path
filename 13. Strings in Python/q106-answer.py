"""
Word Lengths

Take a sentence as input. Print each word's length next to it.
Example: Python (6) is (2) great (5).
"""

sentence = input("Enter your sentence = ")


def check_word_length(sentence):

    sentence = sentence.split()

    return " ".join(f"{word} ({len(word)})" for word in sentence)


answer = check_word_length(sentence)
print(answer)
