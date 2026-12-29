# python Demo.py 
# python Demo.py --h(help)
# python Demo.py --u (usage) vapru kashi help pahije
# python Demo.py 21 7

import sys
def main():

    if(len(sys.argv) == 1):
        print("unable to proceed")
        print("Use --h for getting help")
        print("Use --u for getting the usage of automation script")
        return

    if(len(sys.argv)==2):

        if(sys.argv[1]== "__h" or sys.argv[1]== "__H"):
            print("For division enter 2 numbers separated by space ")
            print(f"Example : python {sys.argv[0]} 21 7")
            return
        
        elif(sys.argv[1]=="__u" or sys.argv[1]=="__U"):
             print(f"Usage : python {sys.argv[0]} 21 7")
             print("First argument: Any Integer ")
             print("Second argument: Any Integer ")
             return
        
        else:
            print("Invalid flag : use either __h or __u")
            return
            


    if(len(sys.argv)!=3):   #filter-- jar 2 arguments nastil(first file name) or more than 2 astil  tar invalid argument madhe yeil ani code terminate hoeil
        print("Invalid no of arguments")
        return

    print("-"*40) #it will print 40 times --
    print("------Marvellous Automation system------")
    print("-"*40)

    No1 = int(sys.argv[1])  
    No2 = int(sys.argv[2])

    Ans = No1 / No2

    print("Division is : ", Ans) 
    print("-"*40) #it will print 40 times --
    print("----------------Thank you---------------")
    print("-"*40)
    


if __name__ =="__main__":
    main()