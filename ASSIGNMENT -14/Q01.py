'''QUESTION:- Write a lambda function which accepts one number and returns square of that number.'''

square = lambda no1 : no1 * no1

def main():
    no = int(input("Enter a number:"))

    ans = square(no)

    print(f"Square of the {no} is:", ans)

if __name__ == "__main__":
    main()