'''QUESTION:- Write a program which accepts one number and prints sum of first N natural numbers.'''

def sum(no2):

    result = 0
    for i in range(1,no2+1):
        result += i

    return result

def main():
    no = int(input("Enter a number:"))

    ans = sum(no)
    print(f"Sum of first {no} natural numbers is:",ans)

if __name__ == "__main__":
    main()