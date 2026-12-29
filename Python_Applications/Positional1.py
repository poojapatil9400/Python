#Positional arguments:  we need to follow the sequence in positional arguments , if sequence is change then output may change 
def display(Name,Marks,Age):
    print("Students Name:",Name) 
    print("Students Marks:",Marks) 
    print("Students Age:",Age)          
    pass

def main():
    display("Rahul",78.90,34)
    display("Pooja",90.89,32)
if __name__ == "__main__":
    main()
