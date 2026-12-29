#code will run serially
import time
def sumCube(No):
    sum =0
    for i in range (1,No+1):
        sum = sum+ (i**3) 
    return sum

def main():

    start_time = time.perf_counter()    #performace counter 

    Data = [10000000,20000000,3000000,40000000,50000000]

    result = []

    for no in Data:
        ret = sumCube(no)
        result.append(ret)

    print(result)
    
    end_time = time.perf_counter() 

    print(f"Time requiered{end_time-start_time:.4f}")

if __name__ =="__main__":
    main()