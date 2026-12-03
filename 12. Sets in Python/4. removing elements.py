fruits = {"Mango", "Apple", "Orange", "Kiwi", "Graphes"}

# in remove method if key doesnot exists then you got keyError
fruits.remove("Apple")
print(fruits)

# If you dont want errors while removing elements if the value doesnot exists
fruits.discard("Kiwi")
print(fruits)

"""
If want to remove all the values from set
 fruits.clear()
 print(fruits)
"""

# Pop() - randomely delete values and it returns the removed values
removed = fruits.pop()
print(f"Removed value is = {removed}")
print(fruits)
