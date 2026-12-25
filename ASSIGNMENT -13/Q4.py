'''QUESTION:- Write a program which accepts one number and prints binary equivalent.'''

def binary(no):

    rev = ""

    if no == 0:
        return "0"
    else:
        while no > 0:
            rem = no % 2
            rev = str(rem) + rev
            no = no // 2

    return rev

def main():
    num = int(input("Enter a number:"))

    ans = binary(num)

    print(ans)

if __name__ == "__main__":
    main()