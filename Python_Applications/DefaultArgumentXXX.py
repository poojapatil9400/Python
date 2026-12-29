def Area(Radius =10.5 ,PI=3.14):  #Error
    Result = None
    Result = PI * Radius * Radius
    return Result
def main():
   Ans = Area() #default argument
   print(Ans)

   Ans = Area(20.5) 
   print(Ans)
   
   Ans= Area(20.5,7.5) #Postional argument this value will be override in area ()
   print(Ans)


if __name__ == "__main__":
    main()