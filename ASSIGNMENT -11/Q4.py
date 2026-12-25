'''QUESTION:- Write a program which accepts one number and prints reverse of that number'''

def reverse_number(no2):
    digit = 0
    rev = 0
    while no2 != 0:
        digit = no2 % 10
        rev = rev * 10 + digit
        no2 = no2 // 10

    return rev

def main():
    no = int(input("Enter a number"))

    ans = reverse_number(no)
    print(ans)

if __name__ == "__main__":
    main()