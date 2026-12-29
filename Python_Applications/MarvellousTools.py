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

    
