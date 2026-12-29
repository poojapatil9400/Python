from MarvellousTools import*
CheckEven = lambda No:No%2==0   #HELPER FUNCTION

Increment = lambda No: No+1

Addtion = lambda A,B: A+B


def main():
    Data = [1,2,3,4,5,6,7,8,9]

    print("Input Data: ", Data)

    FData = list(filterX(CheckEven,Data)) #1.kay kam karaych ahe, 2 kashyavar karayach ahe
    print("Data after filter:", FData)  #2,4,6,8
   
    MData = list(mapX(Increment,FData))
    print("Data after map :", MData)    #3,5,7,9

    RData = reduceX(Addtion, MData)
    print("Data after Reduce :", RData)

if __name__ == "__main__":
    main()