# Strings are immutable, indexing allows in strings

name = "Akash Kumar Ram"

print(name, id(name))
print(name[0])
print(name[-1])

"""
Strings values are not change = 

name[0] = "Z"
print(name)
"""

"""
Here i create a new variable and override the value, i cannot change the 
previous name of value, here the proof the ids are different from each other
"""
name = "Anjali"
print(name, id(name))
