"""
 Fix Q11 so that modifying b does NOT affect a (use .copy() or slicing).
"""

a = [1,2,3]
print(a)
b =a.copy()
# Using slicing b= a[:]
# slicing [start:stop:step]
a[0] = 4
print(a)
print(b)