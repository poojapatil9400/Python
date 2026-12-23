
def CheckEven(No):
    return (No % 2 == 0)

def main():
    Data = [1,2,3,4,5,6]

    print("Input Data:", Data)

    FData = list (filter(CheckEven,Data))   #filter --> object cha data return karto we need to typecast 

    print("Data after filter", FData)

if __name__ == "__main__":
    main()