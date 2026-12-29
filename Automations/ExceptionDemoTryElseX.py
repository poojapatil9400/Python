def main():

    Ans = 0    
    try:
        print("Enter first Number: ")
        No1 = int(input())

        print("Enter second Number: ")
        No2 = int(input())

        Ans = No1 / No2

    except ZeroDivisionError: #21/0
        print("Unable to divide by zero ")

    except ValueError:  #21/g 
         print("Unable to divide with non Integer vlaue ")

    else:
         print("Division is : ", Ans)

    finally:    #finally is used to release the resources 
        print("Inside finally block")
    
if __name__ =="__main__":
    main()