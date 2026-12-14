from Arithmatic import Addition, Subtraction
def main():
    value1= int(input("Enter first Number : "))
    value2 =int(input("Enter second Number : "))

    Ans = Addition(value1,value2)
    print("Addition is :",Ans)

    Ans = Subtraction(value1,value2) 
    print("Subtraction is :",Ans)

if __name__ == "__main__":
    main()
