'''QUESTION:- Write a program which accepts one number and prints all even numbers till that number.'''

def even_no(no2):
    result = []
    for i in range(2,no2+1, 2):
        result.append(i)

    return result

def main():
    no = int(input("Enter a number:"))

    ans = even_no(no)
    print(f"even no till {no} are:", ans)

if __name__ =="__main__":
    main()