#Multi core Processing 
import time
import multiprocessing
import os


def sumCube(No):
    sum =0

    print("PID is: ", os.getpidD())
    for i in range(1,No+1):
        sum = sum+(i**3)
    return sum

def main():

    print("PID of main Process is : ", os.getpid())
    start_time = time.perf_counter()    # perf_counter - performace counter 
    result = []

    Data = [10000000,20000000,3000000,40000000]

    pobj = multiprocessing.Pool()                   #pool contains the multiple proceses

    result = pobj.map(sumCube, Data)

    pobj.close()
    pobj.join()

    end_time = time.perf_counter() 

    print(result)
    print(f"Time requiered{end_time-start_time:.4f}")

if __name__ =="__main__":
    main()