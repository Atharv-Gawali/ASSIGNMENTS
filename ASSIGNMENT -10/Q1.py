'''QUESTION:- Write a program which accepts one number and prints multiplication tabel of that number'''

def multiplication_table(no2):

    result = []
    for i in range(1,11,1):
        result.append(no2*i)

    return result

def main():
    no = int(input("enter a number:"))
    ans = multiplication_table(no)
    print(ans)

if __name__ == "__main__":
    main()