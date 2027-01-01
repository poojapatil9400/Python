def perfectNO(no1):
    sum = 0
    temp = no1
    for i in range(1,no1):
        if(no1%i == 0):
            sum = sum + i
    return sum 


def main ():
    no1= int(input("Enter a the number :"))
    perfect = perfectNO(no1)

    if perfect == no1:
        print("perfect number")
    else:
        print("not a perfect number")
    

if __name__ == "__main__":
    main()