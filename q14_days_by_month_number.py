# Q14. Month number to number of days
m = int(input("Enter month number (1-12): "))

if m in (1, 3, 5, 7, 8, 10, 12):
    print("Number of days: 31")
elif m in (4, 6, 9, 11):
    print("Number of days: 30")
elif m == 2:
    print("Number of days: 28 (29 in a leap year)")
else:
    print("Invalid month number! Enter 1 to 12")
