'''QUESTION:- Write a program which accepts one number and prints all odd numbers till that number.'''

def odd_no(no2):
    Result =[]
    for i in range(1, no2+1, 2):
        Result.append(i)

    return Result
    
def main():
    no = int(input("Enter a number:"))

    ans = odd_no(no)
    print(ans)

if __name__ == "__main__":
    main()