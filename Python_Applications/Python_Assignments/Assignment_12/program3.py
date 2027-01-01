def add (no1,no2):
    return(no1+no2)

def sub (no1,no2):
    return(no1-no2)

def mul (no1,no2):
    return(no1*no2)

def div (no1,no2):
    return(no1/no2)

def main():
    no1 = int(input("Enter a first number :"))
    no2 = int(input("Enter a second number: "))
    a = add(no1,no2)
    print("Additon :", a)

    b = sub(no1,no2)
    print("subtraction :", b)

    c = div(no1,no2)
    print("Division :", c)

    d = mul(no1,no2)
    print("multiplication :", d)

if __name__ == "__main__":
    main()