"""
Write a function that takes a value and returns its "truthiness" explanation — e.g. 0 → falsy, [] → falsy,
 "0" → truthy — for at least 10 different inputs, without using if x: directly (explain manually
"""

import sys


def check_truthfulness(obj)->str:
    if bool(obj):
        return f"{obj} is truthy"
    else:
        return f"{obj} is falsy"


def main():
    print(check_truthfulness(0)) #false
    print(check_truthfulness(1)) #false
    print(check_truthfulness("0")) #true
    print(check_truthfulness("")) #false
    print(check_truthfulness(True)) #true
    print(check_truthfulness(False)) #false
    print(check_truthfulness(None)) #false
    print(check_truthfulness([])) #false
    print(check_truthfulness(())) #false
    print(check_truthfulness({})) #false


"""
"""

if __name__ == "__main__":
    main()