# Q4. Number of days in a month (by name)
days = {
    "january": 31, "february": 28, "march": 31, "april": 30,
    "may": 31, "june": 30, "july": 31, "august": 31,
    "september": 30, "october": 31, "november": 30, "december": 31,
}

month = input("Enter month name: ").strip()
key = month.lower()

if key in days:
    print(f'No of days of "{month.capitalize()}" is : {days[key]}')
    if key == "february":
        print("(29 in a leap year)")
else:
    print("Invalid month name")
