"""Append existing file er data rekhe dei ar notun data add kore, eta existing
data ke remove korena"""

with open("open.txt", "a") as f:
    f.write("Hello World\n")
    f.write("I am a Ai Enginner\n")

"""
x mode = Etai jodi file already exists kore tahole FileExistsError throw korbe ar jodi
        file already exists na kore tahole create kore debe
"""
with open("openworld.txt", "x") as f:
    f.write("Hello Akash\n")
