# Q5. Check whether a character is a vowel
ch = input("Enter a character: ")

if len(ch) != 1 or not ch.isalpha():
    print("Please enter a single alphabet character")
elif ch.lower() in "aeiou":
    print(ch, "is a Vowel")
else:
    print(ch, "is not a Vowel (Consonant)")
