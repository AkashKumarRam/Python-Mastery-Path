"""
Most Common Word

Write a function most_common_word(text) that returns [the word that appears]
most frequently in a given paragraph. Ignore case. If multiple words have
the same highest count, return any one.
"""

text = input("Enter your text = ")


def most_common_word(text):

    text = text.strip().lower().split()

    most_word = ""
    highest_count = 0

    for word in text:

        current_count = text.count(word)

        if current_count > highest_count:
            highest_count = current_count
            most_word = word

    return f"Your highest repeated word is = {most_word}"


answer = most_common_word(text)
print(answer)
