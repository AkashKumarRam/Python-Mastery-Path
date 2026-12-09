"""
Email Validation

Take an email as input. Validate that it contains exactly one @ and atleast
One .,Print "Valid" or "Invalid"
"""

email = input("Enter Your Email = ")


def check_email(email: str):
    if email.count("@") == 1 and "." in email:
        return "Valid"
    else:
        return "Invalid"


answer = check_email(email)
print(answer)
