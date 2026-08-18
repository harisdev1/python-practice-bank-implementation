"""
 Given a = "10", b = 10, check if a == b and a is b. Explain the difference between == and is.
"""

a = "10000000000000000000"
b = 10000000000000000000
print(a == b)
print(int(a) is b)
print(a is b)

# print([1,2] is [1,2])
# print([1,2] == [1,2])


# == means same value ?
# is means same object ?


"""
`==` compares **values**, while `is` compares **object identity**.

* `==` → same value?
* `is` → same object?

Use `==` for value comparison and `is` mainly for identity checks like `x is None`.

"""