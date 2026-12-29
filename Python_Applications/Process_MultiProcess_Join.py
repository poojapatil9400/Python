#Multi Processing
import time
import multiprocessing
def SumEven(No):
    sum = 0
    print("SumEven thread started")
    for i in range (2,No,2):
        sum = sum+i
    print("sum of even elements ", sum)  


def SumOdd(No):
    sum = 0
    print("SumOdd thread started")
    for i in range (1,No,2):
        sum = sum+i
    print("sum of odd elements ", sum)  

def main():

    print("Main thread started")

    start_time = time.perf_counter()

    t1 = multiprocessing.Process(target=SumEven,args=(90000000,))
    t2 = multiprocessing.Process(target=SumOdd,args=(90000000,))

    t1.start()
    t2.start()

    t1.join() #waiting for child thread to execute
    t2.join()
    
    end_time = time.perf_counter()

    print(f"Time Required : {end_time-start_time:.4f}")
    

    print("Main thread terminated...")

if __name__== "__main__":
    main()
    