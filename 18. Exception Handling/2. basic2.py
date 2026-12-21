try:
    num1 = int(input("Enter your first number = "))
    num2 = int(input("Enter your second number = "))
    print(f"Your divison is = {num1/num2}")
except ValueError:
    print("Please enter proper integer value")
except ZeroDivisionError:
    print("Cannot divided by zero, please enter proper integer")
except:
    print("Some error occured")

"""
Jodi tumi multiple error ke ak chance e handle korte chau aki line e tahole
eivabe korbe - 

except(ValueError,TypeError,ZeroDivisionError):
    print("Invalid input, please try again)
"""
