"""
Reverse a string without using slicing ([::-1]) — use a loop.
"""


def main():
    string_to_reverse = input("Enter a string: ")
    reversed_string = ""
    for char in string_to_reverse:
        reversed_string = char+reversed_string
    print(reversed_string)
    print(string_to_reverse[::-1])

#second way
"""
[::1]
0 → 1 → 2 → 3 → 4
h → e → l → l → o
so -1 means reverse order 

"""



if __name__ == "__main__":
    main()