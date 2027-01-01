Maximum = lambda a, b: a if a > b else b

def main():
    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))
    n1 = Maximum(a,b)
    print(n1)

if __name__ == "__main__":
    main()