# Q30. Natural and base-10 logarithm
import math

n = float(input("Enter a positive number: "))

if n > 0:
    print("Natural logarithm (ln)  :", math.log(n))
    print("Base-10 logarithm       :", math.log10(n))
else:
    print("Number must be positive")
