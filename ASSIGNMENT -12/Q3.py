'''QUESTION:- Write a program which accepts two numbers and prints additon, subtraction, multiplication and division'''

def addition(no1, no2):
    add = no1 + no2
    
    return add

def subtraction(no1, no2):
    sub = no1 - no2
    
    return sub

def multiplication(no1, no2):
    mult = no1 * no2
    
    return mult

def division(no1, no2):
    div = no1 / no2
    
    return div

def main():
    value_1 = int(input("Enter a first number:"))
    value_2 = int(input("Enter a second number:"))

    ans1 = addition(value_1, value_2)
    ans2 = subtraction(value_1, value_2)
    ans3 = multiplication(value_1, value_2)
    ans4 = division(value_1, value_2)

    print("addition is:",ans1)
    print("subtraction is:", ans2)
    print("multiplication is:", ans3)
    print("division is:", ans4)

if __name__ == "__main__":
    main()