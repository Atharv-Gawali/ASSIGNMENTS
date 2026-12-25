'''QUESTION:- Write a program which accepts one number and prints that many numbers in reverse order.'''

def reverse(no):

    result = []
    for i in range(no, 0, -1):
        result.append(i)

    return result

def main():
    num = int(input("Enter a number:"))

    ans = reverse(num)

    print(ans)

if __name__ == "__main__":
    main()