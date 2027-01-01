def patt(a):
    for i in range(1,a+1):
        print(" ")
        for j in range(1,a+1):
            print("*", end = " ")
            
def main():
    a = int(input("Enter number: "))
    patt(a)

if __name__ == "__main__":
    main()