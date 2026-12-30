def checkGreater(ino1,ino2):
    if(ino1>ino2):
        print(ino1," is greater")
    elif(ino1<ino2):
        print(ino2," is greater")
    else:
        print("Invalid number")
def main():
    a = int(input("Enter first number"))
    b = int(input("Enter second number"))
    checkGreater(a,b)

if __name__ =="__main__":
    main()