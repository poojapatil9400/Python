def Area(Radius, PI=3.14):  # assign the default value to PI(default value if PI value is not specify )
    Result = None
    Result = PI * Radius * Radius
    return Result
def main():
   Ans = Area(10.5) #Positinal argument (it consider 3.14 value for PI) first value postional para and second value will be consider as default value
   print(Ans)

   Ans = Area(10.5,7.5) #Positinal argument (it consider 7.5 value for PI)
   print(Ans)
   
   Ans= Area(PI=7.5,Radius=10.5) #keyword argument
   print(Ans)


if __name__ == "__main__":
    main()