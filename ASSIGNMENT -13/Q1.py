'''QUESTION:- Write a program which accepts length and width of ractangle and prints area.'''

def area(length, width):
    result = length * width
    return result

def main():
    value_1 = int(input("Enter a length of rectangle:"))
    value_2 = int(input("Enter a width of rectangle:"))

    ans = area(value_1, value_2)

    print("Area of rectangle is:", ans)

if __name__ == "__main__":
    main()