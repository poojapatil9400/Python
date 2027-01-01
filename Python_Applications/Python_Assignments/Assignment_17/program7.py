def patt(no):
    for i in range (1, no+1):
        for j in range(1, no+1):
            print(j, end= "  ")

        print()
def main():
    no = int(input("Enter number: "))
    patt(no)
if __name__ == "__main__":
    main()