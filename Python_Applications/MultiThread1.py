#Serial Processing
def Add(A,B):
    Ans = A+B
    print("Addtion is :",Ans)

def Sub(A,B): 
    Ans = A-B
    print( "subtraction is :",Ans)

def main():
    print("main thread started ")

    Add(11,10)
    Sub (11,10)

    print("main thread terminated")

if __name__ == "__main__":
    main()
