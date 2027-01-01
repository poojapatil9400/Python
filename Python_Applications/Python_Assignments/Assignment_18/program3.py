def frequency(num,c):
    icount =0
    for i in range (len(num)):
            if num[i] == c:
                icount = icount+1
    return icount
def main():
    num = []
    ans =0
    a = int(input("Enter the Number of elements:"))
    for i in range (a):
        n = int(input("Enter the Input elements: "))
        num.append(n)
    c = int(input("Enter element to search their frequency:"))
    ans = frequency(num,c)
    print(ans)

if __name__ == "__main__":
     main()

