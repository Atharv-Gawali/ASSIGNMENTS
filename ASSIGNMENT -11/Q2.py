'''QUESTION:- Write a program which accepts one number and prints count of digits in that number.'''

def count(no2):
    result = 0 

    if(no2 == 0):
        result = 1
    else:
        while no2 != 0:
            no2 = no2 // 10
            result +=1
    
    return result

def main():
    no = int(input("Enter a number"))
    ans = count(no)
    print("Count is:", ans)

if __name__ == "__main__":
    main()