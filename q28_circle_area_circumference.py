# Q28. Area and circumference of a circle
import math

r = float(input("Enter radius of circle: "))

area = math.pi * r ** 2
circumference = 2 * math.pi * r

print(f"Area          = {area:.2f}")
print(f"Circumference = {circumference:.2f}")
