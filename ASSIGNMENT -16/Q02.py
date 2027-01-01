'''QUESTION:- Write a program which contains one function named as ChkNum() which accept one parameter as number. If number is even then it should display "Even number" otherwise display "Odd number" on console.'''

def ChkNum(no):
    if no % 2== 0:
        return("Even number")

    else:
        return("Odd number")

def main():
    num = int(input("Enter a number:"))
    ans = ChkNum(num)

    print(ans)

if __name__ == "__main__":
    main()