"""
Q91. Filter Passing Marks Given an existing dictionary of subjects and
their respective marks, use dictionary comprehension to generate
a new dictionary that includes only the subjects where the student
scored 40 or more (i.e., passed).
"""

subjects = {
    "Mathematics": 97,
    "Physics": 94,
    "Biology": 87,
    "History": 91,
    "Bengali": 38,
    "Sanskrit": 35,
}

passing_students = {sub: mark for sub, mark in subjects.items() if mark >= 40}
print(passing_students)
