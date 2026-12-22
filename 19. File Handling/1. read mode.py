f = open("hello.txt", "r")
content = f.read()
print(content)
f.close()

"""Jodi manually f.close() likhte na chau tahole "with" likhle eta samle nebe
jodi kono error ase tau file close kore debe ar tast perform er poreu
automatically file close kore debe. read(10) mane first 10 ta character
read korbe. Abar read(10) likhle porer 10 ta character read korbe"""

with open("hello.txt", "r") as f:
    content = f.read(10)
    print(content)
    content1 = f.read(10)
    print(content1)
