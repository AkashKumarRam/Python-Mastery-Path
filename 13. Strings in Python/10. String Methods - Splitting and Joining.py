"""
String Methods = Splitting and Joining

split() = Break String into List
join() = Combine List into String
"""

text = "Akash Kumar Ram is a Coder"

print(text.split())


my_list = ["a", "k", "a", "s", "h"]
answer = "".join(my_list)
print(answer)

# If i want to handle numbers
my_list = ["a", "k", "a", "s", "h", 5, 10]
answer = "".join(str(ch) for ch in my_list)
print(answer)
