'''QUESTION:- Write a program which contains one function that accept one number from user and returns true if number is divisible by 5 otherwise return false.'''

def is_divisible(no):
    if no % 5 ==0:
        return True

    else:
        return False

def main():
    num = int(input("Enter a number:"))
    ans = is_divisible(num)

    print(ans)

if __name__ == "__main__":
    main()