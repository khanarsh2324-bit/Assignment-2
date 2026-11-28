# Q21. Compound interest
p = float(input("Enter principal amount: "))
r = float(input("Enter annual rate of interest (%): "))
t = float(input("Enter time (years): "))
n = int(input("Enter times interest compounded per year: "))

amount = p * (1 + r / (100 * n)) ** (n * t)
ci = amount - p

print(f"Compound Interest = {ci:.2f}")
print(f"Total Amount      = {amount:.2f}")
