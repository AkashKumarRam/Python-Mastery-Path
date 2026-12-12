"""
pass by reference = jodi mutable object ke amra function er parameter
e pass korai tahole tar value pass hoina sei object tar puro address
pass hoye jai. Tai jodi tar value change kora hoi tahole jotojaigai
oi mutable object ta ache sobar value change hoye jai
"""


def add_item(nums):
    nums.append(100)
    return f"Inside function value is = {nums}"


nums = [1, 2, 3]

print(add_item(nums))

print(f"Outside function value is = {nums}")


"""
Jodi chau mutable object er value change korte without changing the 
original object tahole deep copy use koro
"""
import copy


def add_items(num):
    num = copy.deepcopy(num)
    num.append(100)
    return f"Inside function value is = {num} {id(num)}"


num = [1, 2, 3]

print(add_items(num))

print(f"Outside function value is = {num} {id(num)}")
