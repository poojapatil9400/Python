def multi(ino):
    for i in range(1,11):
        print(ino*i, end = " ")
def main():
    a = int(input("Enter a number"))
    multi(a)
if __name__ =="__main__":
    main()