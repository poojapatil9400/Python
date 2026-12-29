# python Demo.py --h(help)
# python Demo.py --u (usage) vapru kashi
# python Demo.py 21 7


import sys
def main():

    if(len(sys.argv) == 1):
        print("unable to proceed")
        print("Use --h for getting help")
        print("Use --u for getting the usage of automation script")
        return


    if(len(sys.argv)!=3):   #filter-- jar 2 arguments nastil(first file name) or more than 2 astil  tar invalid argument madhe yeil ani code terminate hoeil
        print("Invalid no of arguments")
        return

    No1 = int(sys.argv[1])  
    No2 = int(sys.argv[2])

    Ans = No1 / No2
    print("Division is : ", Ans) 


if __name__ =="__main__":
    main()