def sumofDigits(no):
    ans = 0
    while no != 0:
        res = no % 10
        ans = ans + res
        no = no //10
    return ans 

def main():
    a = int(input("Enter a number : "))
    iret =  sumofDigits(a)
    print (iret)


if __name__ == "__main__":
    main()

