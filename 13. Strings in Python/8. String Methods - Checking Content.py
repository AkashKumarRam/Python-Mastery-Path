"""
CHECKING CONTENT = Only return (True or False)

isalpha() = All Letters? // Space thakle eta false return korbe
isdigit() = All Digits?  // Float thakle eta false return korbe
isalnum() = AlphaNumeric Only?
isspace() = All Whitespace? // Whitespace ar Space alada
startswith() and endswith()
"""

text = "Akash Kumar Ram"

print(text.isalpha())
print(text.isdigit())
print(text.isalnum())
print(text.isspace())
print(text.startswith("A"))
print(text.endswith("l"))

# Practical Example
age = input("Enter Your age = ")

if age.isdigit():
    if int(age) >= 18:
        print(f"You Can Vote = {age}")
    else:
        print(f"You Cannot Vote = {age}")
else:
    print(f"Please Enter Proper Age = {age}")
