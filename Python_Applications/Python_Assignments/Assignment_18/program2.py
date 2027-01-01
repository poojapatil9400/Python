def max(num):
    max = num[0]
    for i in range(len(num)):
        if num[i]>max:
            max = num[i]
    return max
    
def main():
    
    num = []
    ans =0
    n = int(input("Enter the number of elements:"))
    for i in range(n):
        no = int(input("Enter the number:"))
        num.append(no)
    ans =  max(num)
    print("Maximum number is :", ans)
if __name__ == "__main__":
    main()