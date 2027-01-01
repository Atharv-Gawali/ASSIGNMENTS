'''QUESTION:- Write a program which accepts number from user and print that number of "*" on screen.'''

def main():
    num = int(input("Enter a numer:"))

    for i in range(num):
        print("*", end=" ")

if __name__ == "__main__":
    main()