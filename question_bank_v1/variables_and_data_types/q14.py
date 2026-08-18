"""
Write a function get_size(obj) that uses sys.getsizeof()
to compare memory size of an int, list, and tuple with same values.
"""

import sys


def get_size(obj):
    return sys.getsizeof(obj)


def main():
    number = 1
    number_list = [1]
    number_tuple = (1,)

    print(get_size(number))
    print(get_size(number_list))
    print(get_size(number_tuple))


"""
Output:
28 bytes
64 bytes
56 bytes
"""

if __name__ == "__main__":
    main()