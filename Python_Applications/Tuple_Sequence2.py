#Tuple - Hetrogeneous
#      - Immutable(not changable)
Data = (10,20,30,40)

print(Data)

Data[0]= 11    #ERROR
Data[1]= 21     #ERROR

Data.append(50) #ERROR
print(Data)