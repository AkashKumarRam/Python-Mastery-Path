"""
PAN Card Validation

Take a string as input. Check if it is a valid Indian PAN card number.
Format: 5 uppercase letters + 4 digits + 1 uppercase letter
(Total 10 characters).

Example: ABCDE1234F
"""

pan_number = input("Enter Your PAN Card Number = ")


def check_valid_pan_number(pan_number):

    pan_number = pan_number.strip()

    if len(pan_number) != 10:
        return f"You are entering wrong PAN number = {pan_number}"

    first_five = pan_number[0:5]
    middle_four = pan_number[5:9]
    last_one = pan_number[9]

    if (
        first_five.isalpha()
        and first_five.isupper()
        and middle_four.isdigit()
        and last_one.isalpha()
        and last_one.isupper()
    ):
        return f"Your PAN number is Valid = {pan_number}"
    else:
        return f"Your PAN number is Invalid = {pan_number}"


answer = check_valid_pan_number(pan_number)
print(answer)
