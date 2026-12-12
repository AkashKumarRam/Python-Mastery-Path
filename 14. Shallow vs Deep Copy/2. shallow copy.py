original = [1, 2, 3]

# Ei trick use kore kono object er value ke copy korte parbo
shallow = original.copy()

print(original, id(original))

shallow.append(100)
print(shallow, id(shallow))

# 2nd method to copy value
import copy

value = copy.copy(original)
print(value, id(value))
