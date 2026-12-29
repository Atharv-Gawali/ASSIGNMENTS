'''QUESTION:- Write a lambda function using filter() which accepts a list of numbers and returns a list of even number.'''

check_even = lambda x: x % 2 == 0

def main():
    n = int(input("Enter how many numbers you want:"))

    result = []

    for i in range(1,n+1):
        num = int(input(f"Enter a {i} number:"))
        result.append(num)

    print("list= ", result)

    Fdata = list(filter(check_even, result))

    print("List of even numbers: =", Fdata)

if __name__ == "__main__":
    main()