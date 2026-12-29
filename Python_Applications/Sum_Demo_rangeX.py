def sumCube(No):
    sum =0
    for i in range (1,No+1):
        sum = sum+ (i**3) #4 = 1^3+2^3+ 3^3+4^3
    return sum

print(sumCube(5000000000))