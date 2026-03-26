import random
listofNum=[55,78,98,75]
print(listofNum[1])
listofNum.append(5)
print(listofNum)
print(listofNum.count(55))
sqrNums=[x**2 for x in range(0,100)]
for x in  sqrNums:
    print(x,end=" then " )
randomint=random.randint(0,9999)
print("\n")
print(randomint)
