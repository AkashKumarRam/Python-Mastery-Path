def check_age(age: int):
    if age < 0:
        raise ValueError("Age cannot be negative")
    elif age > 120:
        raise ValueError("Age is not real")
    print("Your age is good")


try:
    check_age(27)
except ValueError as e:
    print(e)
except Exception as e:
    print(e)
