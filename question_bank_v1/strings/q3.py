"""
Count vowels and consonants in a given string.
"""
from math import floor


def main():
  input_string = input("Enter a string: ")
  count_vowels_and_constants(input_string.lower())


def count_vowels_and_constants(value:str):
    vowels_list =["a", "e", "i", "o", "u"]
    vowels_counter=0
    consonants_counter=0
    for letter in value:
        if letter in vowels_list:
            vowels_counter+=1
        #elif letter.isalpha():
        elif 'a'<=letter<='z':
            consonants_counter+=1
    print(vowels_counter)
    print(consonants_counter)



if __name__ == "__main__":
    main()