"""
Vowel Starting Words.

Take a sentence as input. Split it into words and print how many word starts
with a vowel.
"""

text = input("Enter Your sentence = ")


def count_vowel(text):

    vowels = "aeiou"
    count_vowel_words = 0

    split_sentence = text.split()

    for char in split_sentence:

        if char[0].lower() in vowels:
            count_vowel_words += 1

    return f"Number of words starting with vowel is = {count_vowel_words}"


answer = count_vowel(text)
print(answer)
