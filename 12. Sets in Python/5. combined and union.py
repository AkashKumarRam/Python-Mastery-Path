"""
Set Operators =

union(|) = eta duto set kecobined kore duplicates elements remove kore dei
combined(&) = duto set er modhe common value ke print kore
"""

math_students = {"Akash", "Subrata", "Monu", "Tonu"}
science_student = {"Akash", "Monu", "Subrata", "Bhonda"}

print(f"Student in Both streams are = {math_students & science_student}")

print(
    f"Sudents are either math or science streams are = {math_students | science_student}"
)
