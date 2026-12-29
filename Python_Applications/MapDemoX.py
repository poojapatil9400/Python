
CheckEven = lambda No: (No % 2 == 0) #lambda

Increment = lambda No: No+1     #lambda

def main():
    Data = [1,2,3,4,5,6]

    print("Input Data:", Data)

    FData = list (filter(CheckEven,Data))   #filter --> object cha data return karto we need to typecast 
    
    print("Data after filter", FData)

    MData = list(map(Increment,FData))

    print("Data after Map ", MData)

if __name__ == "__main__":
    main()