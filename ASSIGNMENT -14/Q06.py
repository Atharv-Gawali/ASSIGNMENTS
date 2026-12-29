'''QUESTION:- Write a lambda function which accepts one number and returns True if number is odd otherwise False.'''

is_odd = lambda no: no %2 == 1

def main():
    num = int(input("Enter a number:"))

    ans = is_odd(num)

    print(ans)

if __name__ == "__main__":
    main()