# Q13. Week number to week day
n = int(input("Enter week day number (1-7): "))

days = {1: "Monday", 2: "Tuesday", 3: "Wednesday", 4: "Thursday",
        5: "Friday", 6: "Saturday", 7: "Sunday"}

print(days.get(n, "Invalid week number! Enter 1 to 7"))
