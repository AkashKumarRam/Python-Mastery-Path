"""
Accept a string as input. Print its reverse using string slicing
"""


def reverse_string(text):
    reverse = text[::-1]
    return f"Your reversed string is = {reverse}"


text = input("Enter Your Text = ")
answer = reverse_string(text)
print(answer)
