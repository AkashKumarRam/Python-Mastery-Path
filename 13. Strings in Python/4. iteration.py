text = "Programming"

"""
n = len(text)

total = 0

for i in range(0, n):
    if text[i] == "o" or text[i] == "O":
        total += 1
print(total)
"""

"""
total = 0
for char in text:
    if char == "o" or char == "O":
        total += 1
print(total)
"""


n = len(text)
i = 0
while i < n:
    print(text[i])
    i += 1


for index, char in enumerate(text):
    print(f"Index = {index} -> Character = {char}")
