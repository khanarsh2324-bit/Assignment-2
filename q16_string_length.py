# Q16. Length of a string
s = input("Enter a string: ")

# Using built-in len()
print("Length of string:", len(s))

# Without len() (manual counting)
count = 0
for _ in s:
    count += 1
print("Length (manual count):", count)
