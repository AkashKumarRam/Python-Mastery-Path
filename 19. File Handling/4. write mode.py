"""
- Write mode e jodi file already na thake tahole eta error throw korbena
et new file create kore debe

- Write mode er somoi jodi existing same name er file thake tahole Write
mode previous file er sob content remove kore otate new content dele dei.

- Write mode e only string ei write kore. Onno kichu dile TypeError show
korbe
"""

with open("new.txt", "w") as f:
    f.write("Hello Python\n")
    f.write("You are the best\n")

lines = ["Hello Akash\n", "You are the best coder\n", "Start your python journey\n"]
with open("new.txt", "w") as f:
    f.writelines(lines)
