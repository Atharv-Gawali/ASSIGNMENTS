'''QUESTION:- Write a lambda function which accepts one number and returns True if number is even otherwise False.'''

is_even = lambda no: no %2 == 0

def main():
    num = int(input("Enter a number:"))

    ans = is_even(num)

    print(ans)

if __name__ == "__main__":
    main()