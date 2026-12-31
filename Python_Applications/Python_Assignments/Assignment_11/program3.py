
def count_digits(a):
    icount = 0

    while a != 0:
        a = a // 10
        icount = icount + 1

    return icount


def main():
    d= int(input("Enter a number:"))
    c = count_digits(d)
    print("Total digits:", c)


if __name__ == "__main__":
    main()
