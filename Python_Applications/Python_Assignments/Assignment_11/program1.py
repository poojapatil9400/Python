def prime(no):
    bflag = True
    if no<=1 :
        bflag = False
    else:
        for i in range (2,no):
            if no %i == 0:
                bflag = False
                break
    return bflag
    
def main():
    ino = int(input("Enter the number : "))
    iret = prime(ino)
    if iret == True:
        print("Prime Number")
    else:
        print("Not Prime Number")
if __name__ == "__main__":
    main()