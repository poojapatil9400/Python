#Exceptions types when we give the input 
#21/0 -> ZeroDivisionError: division by zero 
#21/g -> ValueError: invalid literal for int() with base 10: 'g'

def main():

    print("Enter first Number: ")
    No1 = int(input())

    print("Enter second Number: ")
    No2 = int(input())

    Ans = No1 / No2
    print("Division is : ", Ans)


if __name__ =="__main__":
    main()

