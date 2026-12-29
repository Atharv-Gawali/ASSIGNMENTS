'''QUESTION:- Write a lambda function using reduce() which accepts a list of numbers and returns the maximum element.'''

from functools import reduce

maximum = lambda a,b:a if a>b else b

def main():
    n = int(input("Enter how many numbers you want:"))

    result = []

    for i in range(1,n+1):
        num = int(input(f"Enter a {i} number:"))
        result.append(num)

    print("list= ", result)

    Rdata = (reduce(maximum, result))

    print("Maximum number is: =", Rdata)

if __name__ == "__main__":
    main()