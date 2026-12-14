import Arithmatic as AR
def main():
    value1= int(input("Enter first Number : "))
    value2 =int(input("Enter second Number : "))

    Ans = AR.Addition(value1,value2)
    print("Addition is :",Ans)

    Ans = AR.Subtraction(value1,value2) 
    print("Subtraction is :",Ans)

if __name__ == "__main__":
    main()
