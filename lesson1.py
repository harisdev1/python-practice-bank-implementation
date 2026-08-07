def main():
    while True:
        try:
            number1:int = int(input("Enter first number: "))
            number2:int  = int(input("Enter second number: "))
            print(f"sum of {number1} and {number2} is {sum(number1,number2)}")
            break
        except ValueError:
            print("Please enter a valid number")


def hello(to:str="World"):
    print("Hello " + to)


def sum(num1    , num2):
    return num1 + num2

if __name__ == '__main__':
    main()
