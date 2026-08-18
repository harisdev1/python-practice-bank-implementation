"""
 Given a sentence, reverse the order of words but keep each word spelled correctly. "I love python" → "python love I".
"""

def main():
    sentence = "I love python"
    sentence_list = sentence.split()
    sentence_list.reverse()
    print(" ".join(sentence_list))






if __name__ == "__main__":
    main()