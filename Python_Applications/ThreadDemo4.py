#Multithreaded code 2 threads - main and t1 -- main is parent thread and t1 is child thread 
import threading
def Demo():
    print("Inside Demo", threading.get_ident())

def Hello():
    print("Inside Hello", threading.get_ident())

def main():
    print("Inside main", threading.get_ident()) 

    t1 = threading.Thread(target=Demo)      #dont give bracket to function we just give name to the pvm ,  pvm automatically call the function 
    t2 = threading.Thread(target=Hello)

    t1.start()
    t2.start()

if __name__== "__main__":
    main()
    