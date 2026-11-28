# Q11. Percentage and grade of five subjects
physics = float(input("Enter Physics marks: "))
chemistry = float(input("Enter Chemistry marks: "))
biology = float(input("Enter Biology marks: "))
maths = float(input("Enter Mathematics marks: "))
computer = float(input("Enter Computer marks: "))

total = physics + chemistry + biology + maths + computer
percentage = total / 5   # each subject out of 100

print("Total marks :", total)
print("Percentage  :", percentage, "%")

if percentage >= 90:
    grade = "A"
elif percentage >= 80:
    grade = "B"
elif percentage >= 70:
    grade = "C"
elif percentage >= 60:
    grade = "D"
elif percentage >= 40:
    grade = "E"
else:
    grade = "F"

print("Grade       :", grade)
