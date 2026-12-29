#MULTI THREADING FINAL CODE
# output depends on microprocessor speed 
#new thread-> ready to run-> run -> dead
#new thread-> ready to run-> run ->waiting->ready to run->run-> dead

#it shares the same adddress space so it run faster without any traffic 
#getident give the unique number of thread 
import time #gets access to system time
import threading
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

    t1 = threading.Thread(target=SumEven,args=(90000000,))
    t2 = threading.Thread(target=SumOdd,args=(90000000,))

    t1.start()
    t2.start()

    t1.join() #waiting for child thread to execute
    t2.join()
    
    end_time = time.perf_counter()

    print(f"Time Required : {end_time-start_time:.4f}")
    

    print("Main thread terminated...")

if __name__== "__main__":
    main()
    