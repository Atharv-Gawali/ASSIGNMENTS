'''QUESTION:- Write a lambda function using filter() which accepts a list of numbers and returns a list of odd onumber.'''

check_odd = lambda x: x % 2 == 1

def main():
    n = int(input("Enter how many numbers you want:"))

    result = []

    for i in range(1,n+1):
        num = int(input(f"Enter a {i} number:"))
        result.append(num)

    print("list= ", result)

    Fdata = list(filter(check_odd, result))

    print("List of odd numbers: =", Fdata)

if __name__ == "__main__":
    main()