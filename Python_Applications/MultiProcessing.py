#code will run serially
import time
import multiprocessing
import os 
def sumCube(No):
    sum =0

    print("PID is : ", os.getpid())
    for i in range(1,No+1):
        sum = sum+(i**3)

    return sum

def main():

    print("PID of main process is : ", os.getpid())
    start_time = time.perf_counter()    #performace counter 

    Data = [10000000,20000000,3000000,40000000,50000000]

    Result = []

    pobj = multiprocessing.Pool()

    Result = pobj.map(sumCube,Data)

    pobj.close()
    pobj.join()

    for no in Data:
        ret = sumCube(no)
        Result.append(ret)

    print(Result)
    
    end_time = time.perf_counter() 

    print(Result)
    print(f"Time requiered{end_time-start_time:.4f}")

if __name__ =="__main__":
    main()