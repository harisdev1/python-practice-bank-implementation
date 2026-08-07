# try:
#     number: int = int(input("Enter number: "))
#     if match := (number % 2 == 0):
#         print("Number is even")
#     else:
#         print("Number is odd")
# except ValueError as e:
#     print(type(e))
# else:
#     print("Running without error")
# finally:
#     print("Running finally")


"""
number of enclosed areas / loops in digits question.
"""

# number = 1245698889
# count = 0
#
# while number > 0:
#     digit = number % 10
#     number = number // 10
#     if digit == 6 or digit == 9:
#         count += 1
#     elif digit == 8:
#         count += 2
#
# print(f"Count is {count}")

"""
Find the smallest and largest number in array 
"""

# numbers = [63,5454,2,66,2267,45789,12,1,56789]
#
# max = numbers[0]
# min = numbers[0]
# for num in numbers:
#     if num > max:
#         max = num
#     if num < min:
#         min = num
# print(max)
# print(min)

try:
    num:int = int(input("Enter a number: "))
    for i in range(1,11,2):
        print(f"{num} X {i} = {num*(i)} ")
except ValueError:
    print("Please enter a number")









