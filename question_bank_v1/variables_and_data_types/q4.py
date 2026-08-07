"""
Convert the string "123" to int and add 10 to it. Then try converting "12a" to int — catch what happens.
"""

val1 = "123"
val2 = "12a"
try:
    val1 = int(val1)+10
    print(val1)
    val2 = int(val2)+10
    print(val2)
except ValueError as e:
    print(e)
    print(val2)
    print(val1)