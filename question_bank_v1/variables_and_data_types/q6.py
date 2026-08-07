"""
Write a function that takes any variable and returns whether
it's mutable or immutable (test with int, str, list, dict, tuple, set). i want hint not soluton
"""
# Solution
# list, dict, and set are mutable.
# int, float, str, bool, tuple, etc. are immutable.

def main():
   print(check_mutable("string"))
   print(check_mutable(4))
   print(check_mutable([1,2,3]))
   print(check_mutable({"a":1}))

def check_mutable(var) -> str:
    if  type(var) in  (list, dict, set):
        return "Mutable"
    else:
        return "Immutable"


if __name__ == "__main__":
    main()

