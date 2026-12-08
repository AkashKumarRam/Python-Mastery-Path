text = "Programming"

# in \ not in

print("p" in text)
print("P" in text)
print("gram" in text)
print("z" not in text)
print("g" not in text)

# Count Vowels
total = 0

for char in text:
    if char in "aeiouAEIOU":
        total += 1
print(f"Total Vowels are = {total}")
