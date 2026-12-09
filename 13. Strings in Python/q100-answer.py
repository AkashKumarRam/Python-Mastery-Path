"""
Sorted Names

Take a list of names as input (comma separated). Split them, sort them
alphabetically, and join them back with "|" as separator.

names = "Akash,Anjali,Subrata,Monu,Tonu,Bhonda"
"""

names = input("Enter names = ")


def sorted_names(names):

    split_names = names.split(",")

    sort_names = sorted(split_names)

    joint_names = " | ".join(sort_names)

    return f"Your final sorted joint names are = {joint_names}"


answer = sorted_names(names)
print(answer)
