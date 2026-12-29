'''QUESTION:- Write a lambda function using reduce() which accepts a list of numbers and returns the product of all elements.'''

from functools import reduce

product = lambda a,b: a*b

def main():
    no = int(input("how many numbers you want?"))

    result = []

    for i in range(1, no+1):
        num = int(input(f"Enter a {i} number"))
        result.append(num)

    print("Numbers are:", result)

    Rdata = reduce(product, result)

    print("Product of all numbers:", Rdata)

if __name__ == "__main__":
    main()