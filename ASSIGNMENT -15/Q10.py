'''QUESTION:- Write a lambda function using filter() which accepts a list of numbers and returns the count of even numbers'''

check_even = lambda x: x %2 == 0

def main():
    no = int(input("how many numbers you want?"))

    result = []

    for i in range(1,no+1):
        num = int(input(f"Enter a number {i}: "))
        result.append(num)

    print("List of numbers:", result)

    fdata = list(filter(check_even, result))

    count = 0
    for no in fdata:
        count = count + 1

    print("count of even numbers in list is:", count)

if __name__ =="__main__":
    main()