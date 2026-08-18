"""
 Convert "hello world" to "Hello World" (title case) without using .title().
"""
from math import floor


def main():
    comparedString="hello world"
    splittedString=comparedString.split()
    print(splittedString)
    result =""
    for word in splittedString:
        result += word[0].upper() + word[1:] + " "



    print(result)





if __name__ == "__main__":
    main()