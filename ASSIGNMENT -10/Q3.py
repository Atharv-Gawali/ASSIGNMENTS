'''QUESTION:- Write a program which accepts one number and prints factorial of that number'''

def factorial(no2):
    result = 1
    for i in range(1,no2+1,1):
        result = result * i

    return result

def main():
    no = int(input("Enter a number:"))

    ans = factorial(no)
    print(f"Factorial of {no} is:", ans)

if __name__ == "__main__":
    main()