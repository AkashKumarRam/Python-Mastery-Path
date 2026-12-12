"""
Address er bhetore value ke change korake mutating bole
"""


def mutate(x):

    x.append(100)
    return f"Inside function = {x,id(x)}"


nums = [1, 2, 3]

print(mutate(nums))
print(f"Outside function = {nums,id(nums)}")
