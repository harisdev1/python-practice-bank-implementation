"""
Write code to swap two variables a = 5, b = 10 without using a third variable
"""

a= 5
b= 10

# First way
a= a+b
b = a-b
a= a-b
print(f"a is {a} and b is {b}")

# second way (pythonic)
c = int(input("Enter first number (c): "))
d = int(input("Enter second number (d): "))

c,d = d,c


print(f"c is {c} and d is {d}")

