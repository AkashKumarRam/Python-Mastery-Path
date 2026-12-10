"""
Username Validation

Take a username as input. Strip any spaces from both sides and check if the
cleaned name starts with a letter (not a digit). Print "Valid" or "Invalid".
"""

username = input("Enter your username = ")


def check_valid_username(username):

    username = username.strip()

    if username[0].isdigit():
        return f"Your username is a Invalid username = {username}"
    else:
        return f"Your username is a Valid username = {username}"


answer = check_valid_username(username)
print(answer)
