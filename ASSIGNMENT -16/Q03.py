'''QUESTION:- Wrire a program which contains one function named as Add()which accepts two numbers from user and retrun addition of that two numbers.'''

def Add():
    no1 = int(input("Enter your first number:"))
    no2 = int(input("Enter your second number:"))

    ans = 0
    ans = no1 + no2
    print("Additon is:", ans)

Add()