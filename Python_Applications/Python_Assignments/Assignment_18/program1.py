def addList(numbers):
   total = 0
   for i in range(len(numbers)):
       total = total+ numbers[i]
   return total

def main():
    n = int(input("Enter number of elements: "))
    numbers = []

    for i in range(n):
        no = int(input("Enter number: "))
        numbers.append(no)
    result = addList(numbers)
    print("Sum of all elements in list: ", result)

if __name__ == "__main__":
    main()
    