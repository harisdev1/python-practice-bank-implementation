"""
Create two variables pointing to the same
 list a = [1,2,3], b = a. Modify b, print a. Explain why a changed (reference vs copy).
"""

a = [1,2,3]
b = a
print(b)
a[0] =4
print(b)

# b holds reference