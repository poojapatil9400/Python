#keyword Arguments: it call by variable name at that time sequence is no matter so we can call by using parameter variable name
def display(Name,Marks,Age):
    print("Students Name:",Name) 
    print("Students Marks:",Marks) 
    print("Students Age:",Age)          
    pass

def main():
    display(Name="Rahul",Marks=78.90,Age=34) 
    #display(Name= "Pooja",Age= 36,90.80)--> Not allowed

  
if __name__ == "__main__":
    main()