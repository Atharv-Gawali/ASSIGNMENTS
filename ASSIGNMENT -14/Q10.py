'''QUESTION:- Write a lambda function which accepts three numbers and returns largest number'''

largest_num = lambda a,b,c: a if a>=b and a>=c else b if b>=a and b>=c else c

def main():
    num1 = int(input("Enter a first number:"))
    num2 = int(input("Enter a second number:"))
    num3 = int(input("Enter a third number:"))

    ans = largest_num(num1, num2, num3)

    print("Largest number is:", ans)

if __name__ == "__main__":
    main()