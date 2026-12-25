'''QUESTION:- Write a program which accepts one number and checks whether it is palindrome or not.'''

def palindrome_or_not(no2):
    temp = no2
    rev = 0
    while no2 != 0:
        digit = no2 % 10
        rev = rev * 10 + digit
        no2 = no2 // 10

    if (temp == rev):
        return True
    else:
        return False

def main():
    no = int(input("Enter a number:"))

    ans = palindrome_or_not(no)

    if (ans == True):
        print("Palindrome")
    else:
        print("Not Palindrome")

if __name__ == "__main__":
    main()