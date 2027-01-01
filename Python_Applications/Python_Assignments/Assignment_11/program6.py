def reverseno(no):
    
    rev = 0
    temp = no
    while no != 0:
        digit = no % 10
        rev = (rev*10)+digit
        no = no // 10
    return rev

def main():
    a = int(input("Enter a number : "))
    iret =  reverseno(a)
    
    if a == iret:
        print("Palindrome")
    else:
        print ("Not palindrome")



if __name__ == "__main__":
    main()

