''' WAP TO DISPLAY : DATA TYPE, MEMORY ADDRESS , SIZE IN BYTES OF A VARIABLE ENTERED
    BY THE USER USING FUNCTION '''

def display(a):
    print("data type:", type(a))
    print("memory address:", id(a))
    print("size in bytes:", a.__sizeof__())

n = int(input("enter a number:"))
display(n)