# Q9. String slicing and operations
str = 'Python is Easy !!!'

print(str)          # Prints the whole string: Python is Easy !!!
print(str[0])       # Character at index 0: P
print(str[::-1])    # Step -1 reverses the string: !!! ysaE si nohtyP
print(str[:])       # Full copy of the string
print(str[-3])      # 3rd character from the end (negative index): !
print(str[3:9])     # Index 3 to 8: hon is
print(str[:5])      # From start up to index 4: Pytho
print(str[0:])      # From index 0 to end: whole string
print(str * 2)      # Repetition: string printed twice, joined together
print(str + "Isn't it")  # Concatenation: joins the two strings
print(str[0:])      # Whole string again

# Strings are IMMUTABLE in Python, so item assignment gives TypeError.
try:
    str[3] = 'X'
except TypeError as e:
    print("Error:", e)  # 'str' object does not support item assignment

print(str)          # Original string is unchanged
