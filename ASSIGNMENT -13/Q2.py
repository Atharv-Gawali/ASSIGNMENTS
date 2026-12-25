'''QUESTION:- Write a program which accepts radius of circle and prints area of circle'''

def area(radius, pi = 3.14):
    result = pi * radius * radius
    return result

def main():
    num1 = int(input("Enter a radius:"))

    ans = area(num1)

    print(ans)

if __name__ == "__main__":
    main()