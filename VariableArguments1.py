#variable number of argument 
def Display(*No): #* mhnje multiple arguments deu shkto 
    print(No)
    print(type(No))
    print(len(No))

def main():
    Display(10,20,30,40,50) #Homogenius data
if __name__ == "__main__":
    main()
