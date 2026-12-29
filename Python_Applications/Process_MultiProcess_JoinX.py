#Multi Processing

import multiprocessing
import os
def SumEven():
    print("SumEven Process started with PID : ", os.getpid()) 
    print("PID of Parent of SumEven is : ",os.getppid()) #same pid because of same parent
  
def SumOdd():
    print("SumOdd Process started with PID : ", os.getpid())  
    print("PID of Parent of SumOdd is : ",os.getppid())  #same pid because of same parent
      

def main():

    print("Main Process started with PID:",os.getpid())     #main process cha pid
    print("PID of Parent Process of Main Process is :",os.getppid()) #print the pid of command prompt 

    t1 = multiprocessing.Process(target=SumEven)
    t2 = multiprocessing.Process(target=SumOdd)

    t1.start()
    t2.start()

    t1.join() #waiting for child thread to execute
    t2.join()

    print("Main Process terminated...")

if __name__== "__main__":
    main()
    