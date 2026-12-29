'''QUESTION:- Write a lambda function which accepts one number and returns cube of that number.'''

cube = lambda no: no ** 3

def main():
    num = int(input("Enter a number:"))

    ans = cube(num)

    print(f"Cube of the {num} is:", ans)

if __name__ == "__main__":
    main()