# Q6. Biggest of two numbers
a = float(input("Enter first number: "))
b = float(input("Enter second number: "))

if a > b:
    print(a, "is the biggest")
elif b > a:
    print(b, "is the biggest")
else:
    print("Both numbers are equal")
