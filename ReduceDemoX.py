#Reduced - it takes 2 functions and return the only one value
from functools import reduce
CheckEven = lambda No:(No % 2 == 0)

Increment = lambda No: No+1

Addition = lambda A,B : A+B

def main():
    Data = [1,2,3,4,5,6]

    print("Input Data:", Data)

    FData = list (filter(CheckEven,Data))   #filter --> object cha data return karto we need to typecast 
    print("Data after filter", FData)

    MData = list(map(Increment,FData))
    print("Data after Map ", MData)

    RData = reduce(Addition,MData)
    print("Data after Reduce ", RData)

if __name__ == "__main__":
    main()