'''QUESTION:- Write a program which contains one function ChkGreater() that accepts two numbers and prints the greater number '''

def ChkGreater():
    no1 = int(input("Enter first number:"))
    no2 = int(input("Enter second number:"))

    if(no1>no2):
        print(no1,"is grater than", no2)
    else:
        print(no2, "is greater than", no1)

ChkGreater()