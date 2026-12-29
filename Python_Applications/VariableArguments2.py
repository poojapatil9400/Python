#variable number of argument 

def Display(*No): 
    print(No)
    print(type(No))
    print(len(No))

def main():
    Display(11,5.6,"Pooja",True)    #Hetregenous data
if __name__ == "__main__":
    main()
