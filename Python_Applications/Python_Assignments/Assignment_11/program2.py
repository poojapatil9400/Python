def prime(no):
    bflag = True
    if no<=1 :
        bflag = False
    else:
        for i in range (2,no):
            if no % i == 0:
                bflag = False
                break
    return bflag

def main():
    ino = int(input("Enter a number "))
    ret = prime(ino)
    if(ret==True):
        print("Prime number")
    else:
        print("not prime number ")

if __name__ == "__main__":
    main()      