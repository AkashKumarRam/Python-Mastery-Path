"""
Read a sentence from the user. Count and print the total number of vowels
(a,e,i,o,u, case-insensitive) present in it, using a loop.
"""

text = input("Enter Your sentence = ")


def count_vowels(text):
    total = 0

    for char in text:
        if char in "aeiouAEIOU":
            total += 1
    return f"Total number of vowel is = {total}"


answer = count_vowels(text)
print(answer)
