'''QUESTION:- Write a lambda function which accepts two numbers and returns minimum number'''

min_num = lambda a,b: a<b

def main():
    num1 = int(input("Enter a number 1:"))
    num2 = int(input("Enter a number 2:"))

    ans = min_num(num1, num2)

    if (ans == True):
        print(f"{num1} is lesser than {num2}")
    else:
        print(f"{num2} is lesser than {num1}")

if __name__ == "__main__":
    main()