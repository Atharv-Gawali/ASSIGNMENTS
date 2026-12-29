'''QUESTION:- Write a lambda function using map() which accepts a list of numbers and returns a list of squares of each number.'''

square = lambda x: x*x

def main():
    n = int(input("Enter how many numbers you want:"))

    result = []

    for i in range(1,n+1):
        num = int(input(f"Enter a {i} number:"))
        result.append(num)

    print("list= ", result)

    mdata = list(map(square, result))

    print("Squares of list =", mdata)

if __name__ == "__main__":
    main()