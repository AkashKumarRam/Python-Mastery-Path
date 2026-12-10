"""
Unique Words Count

Take a paragraph as input. Print the count of unique words in it
(case insensitive)
"""

paragraph = input("Enter your paragraph = ")


def check_unique_words(paragraph):

    sentence_list = paragraph.lower().split()

    unique_word_count = len(set(sentence_list))

    return f"Your unique words are = {unique_word_count}"


answer = check_unique_words(paragraph)
print(answer)
