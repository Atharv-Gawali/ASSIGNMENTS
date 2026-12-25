'''QUESTION:- Write a program which accpts one number and prints sum of digits'''

def summation_digit(no2):
    digit = 0
    sum = 0

    while no2 != 0:
        digit = no2 % 10
        sum = sum + digit
        no2 = no2 // 10

    return sum

def main():
    no = int(input("Enter a number:"))
    ans = summation_digit(no)

    print(ans)

if __name__ == "__main__":
    main()