from functools import reduce
from operator import add
CheckEven = lambda No : (No % 2 == 0)   #Lambda

square = lambda No: (No*No)

add = lambda No1,No2:(No1+No2)
def main():
    Data = []
    no = int(input("Enter a number of elements you want to add in list: "))
    for i in range (no):
        value = int(input("Enter a number: "))
        Data.append(value)

    print("Input Data:", Data)

    FData = list (filter(CheckEven,Data))   #filter --> object cha data return karto we need to typecast so we typecast in list

    print("Data after filter", FData)

    Mdata = list(map(square,FData))

    print("Data after map", Mdata)

    rdata = reduce(add,Mdata)
    print(rdata)

if __name__ == "__main__":
    main()