"""
 Find the first non-repeating character in a string (e.g. "swiss" → "w"). Same as LeetCode #387.
"""
from collections import Counter


def main():
    word = "swiss"
    firstCharacter =""

    for i in word:
        count = 0
        for j in range(len(word)):
            if i == word[j]:
                count+=1
        if count==1:
            firstCharacter = i
            break

    print(firstCharacter)


 #pythonic way is counter





if __name__ == "__main__":
    main()







