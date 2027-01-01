def patt(a):
    for i in range(a, 0, -1):
        for j in range(i):
            print("*", end=" ")

        print()


def main():
    a = int(input("Enter number: "))
    patt(a)


if __name__ == "__main__":
    main()