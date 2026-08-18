"""
Count the frequency of each character in a string and return it as a dictionary.
"""


def main():
    sentence = "I love python".replace(" ","")
    emptyDict = {}

    for j in sentence:
        if j not in emptyDict:
            emptyDict[j] = 1
        else:
            emptyDict[j] += 1

    print(emptyDict)


if __name__ == "__main__":
    main()







