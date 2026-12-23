import Marvellous_List
def main():

    Data=[]

    Size = int(input("Enter number of elements :"))
    
    print("Please Enter the elements :")
    
    for i in range(Size):
        No = int(input())
        Data.append(No)
    Ans = Marvellous_List.Summation(Data)
    print("Summation is : ", Ans)

    
if __name__ == "__main__":
    main()