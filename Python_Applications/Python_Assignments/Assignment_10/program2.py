def sumofN(no):
    sum = 0

    for i in range(1, no + 1):
        sum = sum + i

    return sum

def main():
    a = int(input("Enter a number: "))
    Ans = sumofN(a)
    print("Sum is:", Ans)

if __name__ == "__main__":
    main()