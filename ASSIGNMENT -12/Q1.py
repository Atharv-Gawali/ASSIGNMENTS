'''QUESTION:- Write a program which accepts one character and checks whether it is vowel or constant'''

def vowel(char1):
    vowel = ('a','e','i','o','u')

    if char1.lower() in vowel:
        return True
    else:
        return False


def main():
    char = input("Enter a character:")

    ans = vowel(char)

    if ans == True:
        print("Vowel")
    else:
        print("Constant")

if __name__ == "__main__":
    main()