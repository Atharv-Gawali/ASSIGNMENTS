'''QUESTION:- Write a lambda function which accepts one number and returns True if number divisible by 5'''

divisible = lambda no: no % 5 == 0

def main():
    num = int(input("Enter a number:"))

    ans = divisible(num)

    print(ans)

if __name__ == "__main__":
    main()