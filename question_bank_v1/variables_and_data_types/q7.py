"""
Print the minimum and maximum value
 of a Python int — explain what you find (hint: unlike C, Python ints don't overflow).
"""

import sys

print(sys.maxsize)
print(sys.maxsize+1)
print(type(sys.maxsize))

"""
Python integers don't have a fixed minimum or maximum value
like C's int. They have arbitrary precision and can grow as large as available memory allows. sys.maxsize
is not the maximum Python int; it represents the maximum platform-sized integer/index value.
"""