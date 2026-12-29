# output depends on microprocessor speed 
def SumEven(No):
    sum = 0
    for i in range (2,No,2):
        sum = sum+i
    print("sum even elements ", sum)  


def SumOdd(No):
    sum = 0
    for i in range (1,No,2):
        sum = sum+i
    print("sum odd elements ", sum)  


def main():
    SumEven(10000000)
    SumOdd(100000000)  
if __name__== "__main__":
    main()
    