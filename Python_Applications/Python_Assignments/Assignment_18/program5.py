import MarvellousNum

def ListPrime(Arr):

    total = 0

    for i in range(len(Arr)):

        if MarvellousNum .ChkPrime(Arr[i]):
            total = total + Arr[i]

    return total


def main():

    num = []

    n = int(input("Enter number of elements: "))

    for i in range(n):
        no = int(input("Enter number: "))
        num.append(no)

    ans = ListPrime(num)

    print("Addition of prime numbers:", ans)


if __name__ == "__main__":
    main()