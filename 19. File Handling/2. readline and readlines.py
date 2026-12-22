with open("hello.txt", "r") as f:
    line1 = f.readline()
    print(line1.strip())
    line2 = f.readline()
    print(line2.strip())

"""
readlines() = eta line by line read kore ar prottekta line ke List er modhe
              save kore dei
"""
with open("hello.txt", "r") as f:
    lines = f.readlines()
    print(lines)

    for line in lines:
        print(line.strip())
