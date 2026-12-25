'''QUESTION:- Write a program which accepts one number and checks whether it is prfect number or not.'''

def perfect(num2):
    
    sum =0 

    for i in range(1, num2,1):
        if (num2 % i == 0):
            sum = sum + i

    if num2 == sum:
        return True
    else:
        return False

def main():
    num = int(input("Enter a number:"))

    ans = perfect(num)

    if ans == True:
        print("Perfect number")
    else:
        print("Not perfect number")

if __name__ == "__main__":
    main()