"""
Clean Phone Number

Take a phone number as input in the format +91-98765-43210. Remove all
dashes and the country code. Print the cleaned 10-digit number.
"""

number = input("Enter Your Phone Number = ")


def clean_number(phone_number):

    phone_number = phone_number.replace("-", "")
    phone_number = phone_number.replace("+91", "")

    return f"Your Cleaned number is = {phone_number}"


answer = clean_number(number)
print(answer)
