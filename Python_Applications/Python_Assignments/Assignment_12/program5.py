def startno(no):
    for i in range (no, 0,-1):
            print(i, end = " ")

def main ():
    no1= int(input("Enter a number:"))
    startno(no1)

if __name__ == "__main__":
    main()