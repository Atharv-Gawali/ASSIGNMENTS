'''QUESTION:- Write a program which accepts marks and displays grade.'''

def grade(marks):
    if marks >= 75:
        return "Distinction"
    elif marks >= 60:
        return "First class"
    elif marks >= 50:
        return "Second class"
    else:
        return "Fail"

def main():
    num = int(input("Enter a marks out of 100:"))

    ans = grade(num)

    print("Grade:", ans)

if __name__ == "__main__":
    main()