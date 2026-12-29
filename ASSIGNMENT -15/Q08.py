'''QUESTION:- Write a lambda function using filter() which accepts a list of numbers and returns a list of numbers divisible by both 3 and 5.'''

check_divisible = lambda x: (x % 3 == 0) and (x % 5 == 0)

def main():
    no = int(input("how many numbers you want?"))

    result = []

    for i in range(1, no+1):
        num = int(input(f"Enter a {i} number"))
        result.append(num)

    print("Numbers are:", result)

    Fdata = list(filter(check_divisible, result))

    print("List of numbers divisible by both 3 and 5", Fdata)

if __name__ == "__main__":
    main()