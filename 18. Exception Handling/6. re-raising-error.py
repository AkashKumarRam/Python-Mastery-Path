def check_age():
    try:
        age = int(input("Enter Your age = "))
        if age < 0:
            raise ValueError("Age cannot be negative")
        elif age > 150:
            raise ValueError("Age is not real")
    except ValueError as e:
        print(f"Inside function error is = {e}")
        # Jodi chau inside function er error take baire acces korte tahole use raise
        raise
    except Exception as e:
        print(f"Inside function error is = {e}")


try:
    check_age()
except Exception as e:
    print(f"Outside function error is = {e}")
else:
    print("Success")
