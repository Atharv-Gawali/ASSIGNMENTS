'''QUESTION:- Write a lambda function using reduce() which accepts a list of numbers and returns the addtion of all elements.'''

from functools import reduce

addition = lambda a,b: a + b

def main():
    n = int(input("Enter how many numbers you want:"))

    result = []

    for i in range(1,n+1):
        num = int(input(f"Enter a {i} number:"))
        result.append(num)

    print("list= ", result)

    Rdata = (reduce(addition, result))

    print("Addition of numbers: =", Rdata)

if __name__ == "__main__":
    main()