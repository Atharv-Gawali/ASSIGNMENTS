'''QUESTION:- Write a lambda function which accepts two numbers and returns multiplication.'''

multiplication = lambda a,b : a*b

def main():
    num1 = int(input("Enter a first number:"))
    num2 = int(input("Enter a second number:"))

    ans = multiplication(num1, num2)

    print("multiplication is:",ans)

if __name__ == "__main__":
    main()