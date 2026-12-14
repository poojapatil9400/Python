def Addition(No1, No2):
    Result=0
    Result = No1+No2 #Result is local variable of Addition function
    return Result

def Subtraction(No1, No2):
    Result=0
    Result = No1-No2 #Result is local variable of subtraction function
    return Result

def main():
    value1= int(input("Enter first Number : "))
    value2 =int(input("Enter second Number : "))

    Ans = Addition(value1,value2)
    print("Addition is :",Ans)

    Ans = Subtraction(value1,value2) #reuse the Ans variable for both functions  in main function
    print("Subtraction is :",Ans)

if __name__ == "__main__":
    main()
