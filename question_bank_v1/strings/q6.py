from collections import Counter


def main():
    print(is_anagram("eat","tea"))
    print(is_anagram2("eat","tea"))



def is_anagram(literal1, literal2):
    if len(literal1) != len(literal2):
        return False
    used = [False] * len(literal2)
    for i in range(len(literal1)):
        found = False
        for j in range(len(literal2)):
            if literal1[i] == literal2[j] and not used[j]:
                used[j] = True
                found = True
                break
        if not found:
            return False

    return True
def is_anagram2(literal1:str, literal2:str):
    text1= literal1.replace(" ","")
    text2 = literal2.replace(" ","")
    return Counter(text1) == Counter(text2)

if __name__ == "__main__":
    main()