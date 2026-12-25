'''QUESTION:- Write a program which accepts one number and prints its factors'''

def factors(no1):
    
    result = []
    for i in range(1, no1 + 1):
        if (no1 % i == 0):
            result.append(i)

    return result

def main():
    no = int(input("Enter a number:"))

    ans = factors(no)
    print(ans)

if __name__ == "__main__":
    main()