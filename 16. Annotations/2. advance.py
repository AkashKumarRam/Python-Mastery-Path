"""
jodi chau kono list pathate tahole num:list evabe dite paro kintu jodi
chau list er bhetorer value specific kon datatypes er thake tahole
num:list[int] evabe korte paro
"""

# Second method type annotation likhar, eta older version of python e use hoto
from typing import List, Dict, Set


def maxi_marks(marks: List[int]) -> int:
    return max(marks)


def max_marks(marks: list[int]) -> int:
    return max(marks)


marks = [1, 2, 3, 4, 5]

answer = max_marks(marks)
print(answer)


# Jodi chau multiple datatypes aste pare tahole evabe use korbe
def print_list(lst: list[str | int]):
    print(lst)


print_list([1, 2, 3, "Akash"])
