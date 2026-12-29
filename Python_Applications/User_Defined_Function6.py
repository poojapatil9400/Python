def Addition(No1, No2):
    Result=0
    Result = No1+No2 #Result is local variable
    return Result

def main():
    value1= int(input("Enter first Number : "))
    value2 =int(input("Enter second Number : "))

    sum = Addition(value1,value2)

    print("Addition is :",sum)

if __name__ == "__main__":
    main()
