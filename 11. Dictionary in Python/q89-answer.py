"""
Given a dictionary of subjects or their marks, sort it by marks in descending
order. Then, print only the top 3 subjects with the higest marks.
"""

subjects = {
    "Mathematics": 97,
    "Physics": 94,
    "Biology": 87,
    "History": 91,
    "English": 77,
    "Computer": 100,
}

sorted_marks = sorted(subjects.items(), key=lambda mark: mark[1], reverse=True)

top_scores = sorted_marks[0:3]

for sub, num in top_scores:
    print(f"Subject {sub} -> Marks {num}")
