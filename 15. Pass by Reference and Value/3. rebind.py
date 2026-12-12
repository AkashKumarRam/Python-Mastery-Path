"""
"=" ( ei sign ta use korle new varible e assign hoi value mane rebind hoi
tai original object er value ar rebinded object er value alada hoi)
"""


def rebind(x):

    x = [100, 200, 300]
    return f"Inside function = {x,id(x)}"


nums = [1, 2, 3]

print(rebind(nums))
print(f"Outside function = {nums,id(nums)}")
