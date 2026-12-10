"""
Palindrome Check

Write a function is_palindrome(text) that returns True if the given string
is a palindrome (ignoring case and spaces)
"""

text = input("Enter your text = ")


def is_palindrome(text):

    text = text.lower().replace(" ", "")

    return text == text[::-1]

    # if cleaned_text == cleaned_text[::-1]:
    #     return f"It's a Palindrome Word : True = {cleaned_text}"
    # else:
    #     return f"It is not a Palindrome Word : False = {cleaned_text}"


answer = is_palindrome(text)
print(answer)
