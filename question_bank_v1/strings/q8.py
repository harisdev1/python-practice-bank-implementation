"""
Remove all whitespace from a string without using .replace().
"""


def main():
    input_string = "Text\twith\nwhite\tspaces       "
    print(input_string)
    emptyString = ""
    whiteSpaceList = [" ","\t","\n"]
    for char in input_string:
        if char not in whiteSpaceList:
            emptyString += char
    input_string = emptyString
    print(input_string)



if __name__ == "__main__":
    main()







