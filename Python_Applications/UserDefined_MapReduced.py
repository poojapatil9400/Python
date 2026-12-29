def CheckEven(No):
    return(No%2==0)

def Increment(No):
    return(No+1)

def Addtion (A,B):
    return A+B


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

# [3,5,7,9]
def reduceX(Task, Elements):   
    Ret = 0
    for No in Elements:
        Ret = Task(Ret,No)
    return Ret

    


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