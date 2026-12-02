"""
Q92. Combine Lists into Dictionary You have two separate lists:
one containing subject names and another containing corresponding marks.
Create a dictionary from these two lists using dictionary comprehension,
mapping each subject to its mark.
"""

subjects = ["Maths", "Physics", "Biology", "History"]
numbers = [97, 94, 87, 91]

students_scores = {sub: mark for sub, mark in zip(subjects, numbers)}
print(students_scores)
