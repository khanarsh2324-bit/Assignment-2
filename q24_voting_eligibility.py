# Q24. Voting eligibility
age = int(input("Enter your age: "))

if age >= 18:
    print("You are eligible for voting")
else:
    print("You are not eligible for voting")
    print("Wait for", 18 - age, "more year(s)")
