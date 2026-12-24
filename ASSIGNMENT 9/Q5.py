'''QUESTION:- Write a program which accepts one number and checks whether it is divisible by 3 and 5'''

check = lambda x : (x %3 == 0) & (x%5 == 0)

x = int(input("Enter number:"))
if check(x):
    print("Number is divisible by 3 and 5")
else:
    print("Number is not divisible by 3 and 5")