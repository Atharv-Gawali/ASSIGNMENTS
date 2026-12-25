'''QUESTION:- Write a program which accepts one number and prints that many numbers startion from 1.'''

def numbers(no):

    result = []
    for i in range(1, no + 1):
        result.append(i)

    return result

def main():
    num = int(input("Enter a number:"))

    ans = numbers(num)

    print(ans)

if __name__ == "__main__":
    main()