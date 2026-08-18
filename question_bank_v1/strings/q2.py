"""
Check if a string is a palindrome (e.g. "madam"). Case-insensitive.
"""
from math import floor


def main():
  input_string = input("Enter a string: ")
  if check_palindrome(input_string):
      print("Palindrome")
  else:
      print("Not a palindrome")



def check_palindrome(value:str):
    value = value.lower()
    if len(value) <1:
        return False
    elif len(value) ==1:
        return True
    else:
        last_index=len(value)-1
        is_palindrome=True
        for i in range(floor(len(value)/2)):
        #for i in range(len(value) // 2):    Pythonic way
            if value[i] != value[last_index]:
                is_palindrome=False
                break
            else:
                last_index-=1
    return is_palindrome


if __name__ == "__main__":
    main()