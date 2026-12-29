import sys
def main():

    No1 = int(sys.argv[1])  #python FunctionalCLA.py 21 (ekach input value dili and we take 2 iput values so its give the error )
    No2 = int(sys.argv[2])

    Ans = No1 / No2
    print("Division is : ", Ans) #IndexError: list index out of range


if __name__ =="__main__":
    main()