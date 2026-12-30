def divisble(no):
    if no%3 == 0 and no%5 == 0 :
        print("Divisible by 3 and 5 ")
    else:
        print("Not Divisible by 3 and 5 ")
        
def main():
    a = int(input("Enter a number : "))
    divisble(a)
if __name__ =="__main__":
    main()