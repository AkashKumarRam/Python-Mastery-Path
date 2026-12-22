"""
Best way to read. Ekhane besi memory use hobena.
Prottekta line e jabe setake read kore print kore debe then memory theke
uriye debe. Then next line je jabe otake memory te rekhe print korabe then
otake memory theke uriye debe,erom vabe porpor cholte thakbe.
"""

try:
    with open("hello.txt", "r") as f:
        for line in f:
            print(line.strip())
except FileNotFoundError:
    print("File does not found")
except:
    print("Some error occurred")
