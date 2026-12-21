try:
    num1 = int(input("Enter your first number = "))
    num2 = int(input("Enter your second number = "))
    print(f"Your divison is = {num1/num2}")

# Error ke amra eivabe dhorte pari. Exception likhle je error asbe take
# amra dhorte parbo
except Exception as e:

    # Kono class er name jante __name__ use hoi
    print(type(e).__name__)
    print(f"Error message = {e}")
