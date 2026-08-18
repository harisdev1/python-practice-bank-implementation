"""
 Take user input and print whether it's a digit, alphabet, or symbol using string methods then without it.
"""

inputValue = input("Enter value: ")


# first way

# if inputValue.isdigit():
#     print("Digit")
# elif inputValue.isalpha():
#     print("Alphabet")
# else:
#     print("Symbol")

#Second way
"""
0–9  → 48–57
A–Z  → 65–90
a–z  → 97–122
"""

valueInAscii = ord(inputValue)

if 48<=valueInAscii<=57:
    print("Digit")
elif 97<=valueInAscii<=122:
    print("Alphabet")
else:
    print("Symbol")

