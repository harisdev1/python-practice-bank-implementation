"""
 Check and print the type of: 5, 5.0, "5", True, [5], (5,), {5}, {"a":5}.
"""

valuesToCheck = [5,5.0,"5",True,[5],(5,),{5},{"a":5}]

for value in range(len(valuesToCheck)):
    print(type(valuesToCheck[value]))

 # pythonic way
for value in valuesToCheck:
    print(type(value))