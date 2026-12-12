def add_num(a: int, b: int) -> int:
    return a + b


answer = add_num(5, 8)
print(answer)


# Jodi function kono kichu return na kore tahole None kore debe
def calculate_maximun(a: int, b: int, c: int) -> None:
    print(f"Maximum number is = {max(a,b,c)}")


calculate_maximun(5, 9, 8)
