"""
Reverse Word Order

Take a sentence as input. Reverse the order of words (not the characters in
each word). Example: "python is fun" -> "fun is python"
"""

sentence = input("Enter your sentence = ")


def reverse_words(sentence):

    sentence = sentence.split()
    sentence = " ".join(sentence[::-1])

    return f"Your reversed sentence is = {sentence}"


answer = reverse_words(sentence)
print(answer)
