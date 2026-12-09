text = "akash is a good coder and is learning python"
# Expected Output = python learning is and coder good a is akash

answer = text.split()
answer = " ".join(answer[::-1])

print(answer)
