'''QUESTION:- Write a program which accept number from user and check whether that number is positive or negative ot zero.'''

def chk_num(no):
    if no == 0:
        return("Zero")

    elif no > 0:
        return("Positive")

    else:
        return("Negative")

def main():
    num = int(input("Enter a number:"))

    ans = chk_num(num)

    print(ans)

if __name__ == "__main__":
    main()