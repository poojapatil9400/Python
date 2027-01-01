def areaofRect(no1,no2):
    Area = no1*no2
    return Area

def main ():
    no1= int(input("Enter a the width of rectangle:"))
    no2= int(input("Enter a the length of rectangle:"))
    area = areaofRect(no1, no2)
    print(area)

if __name__ == "__main__":
    main()