"""
pass by value = jokhon kono immutable object er value ke amra onno kono
funaction e parameter e pass korabo tokhon parameter e pathano value ar
jon value take pass koralam tar value same holeu tar address sompurno
alada hoi
"""


def add_number(num):
    num = num + 1
    return f"Inside Function value is = {num} {id(num)}"


num = 10
print(add_number(num))

print(f"Outside function value is = {num} {id(num)}")
