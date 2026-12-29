def CheckEven(No):
    return(No%2==0)

def Increment(No):
    return(No+1)


def filterX(Task,Elements): #task madhe checkeven and elements madhe data 
    Result = []
    for No in Elements:
        Ret =Task(No)

        if(Ret==True):
            Result.append(No)

    return Result

def mapX(Task, Elements):
    Result = []
    for No in Elements:
        Ret = Task(No)
        Result.append(Ret)
        
    return Result

def main():
    Data = [1,2,3,4,5,6]

    print("Input Data: ", Data)

    FData = list(filterX(CheckEven,Data)) #1.kay kam karaych ahe, 2 kashyavar karayach ahe

    print("Data after filter", FData)
   
    MData = list(mapX(Increment,FData))
    print("Data after map", MData)

if __name__ == "__main__":
    main()