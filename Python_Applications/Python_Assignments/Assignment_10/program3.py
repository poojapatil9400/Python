def FactorialNo(no):
    fact =1 
    while(no>0):

       fact = fact * no
       no = no - 1

    return fact 

def main():
    a = int(input("Enter a number: "))
    Ans = FactorialNo(a)
    print("fact :", Ans)

if __name__ == "__main__":
    main()