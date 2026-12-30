def oddSeries(no):
   for i in range(1,no+1):
       if i %2 == 1:
         print(i , end = " ")
       
def main():
    a = int(input("Enter a number: "))
    oddSeries(a)
    

if __name__ == "__main__":
    main()