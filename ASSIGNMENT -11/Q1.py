'''QUESTION:- Write a program which accepts one number and checks whtether it is prime or not.'''

def is_prime(no2):
    if (no2 ==2):
        return True
    else:
        for i in range(2,no2):
                if (no2%i == 0):
                    return False

                    break
        else:
            return True

def main():
    no = int(input("Enter a number:"))
    ans = is_prime(no)

    if (ans == False):
        print("not prime number")
    else:
        print("Prime number")

if __name__ == "__main__":
    main()