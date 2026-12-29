'''QUESTION:- Write a lambda function using filter() which accepts a list of strings and returns a list of strings having length greather than 5.'''

check_length = lambda x: len(x)>5

def main():
    no = int(input("how many string you want?"))

    result = []

    for i in range(1, no+1):
        strings = input(f"enter a {i} string:")
        result.append(strings)

    print("Strings are:", result)

    Fdata = list(filter(check_length, result))

    print("List of strings which length is greather than 5:", Fdata)

if __name__ == "__main__":
    main()