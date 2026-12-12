"""
Mutable object e jokhon "=" sign thake tokhon object er value copy hoi na
referrence copy hooi.
"""

original = [1, 2, 3]

print(original, id(original))

copy = original
copy.append(100)
print(copy, id(copy))

# is = duto object er address check kore same ache kina
print(original is copy)

# == eta duto object er value check kore same ache kina
print(original == copy)


# Example
a = [1, 2, 3]
b = [1, 2, 3]

print(a is b)
print(a == b)
