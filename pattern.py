# pattern.py

# Pattern 1: Stars Increasing
print("*")
for i in range(1, 5):
    print("*" * (i + 1))

print()

# Pattern 2: Numbers Increasing
for i in range(1, 6):
    for j in range(1, i + 1):
        print(j, end="")
    print()

print()

# Pattern 3: Alphabets Increasing
for i in range(1, 6):
    for j in range(i):
        print(chr(65 + j), end="")
    print()

print()

# Pattern 4: Repeated 5s
for i in range(1, 6):
    print("5" * i)

print()

# Pattern 5: Stars Decreasing
for i in range(5, 0, -1):
    print("*" * i)