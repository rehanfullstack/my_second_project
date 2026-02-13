# wap to print 1-10 using for loop
for i in range(1,11):
    print(i)

for i in range(10,0,-1):
    print(i)

for i in range(5,51,5):
    print(i)

sum= 0
for i in range(1,11):
    sum=sum+i
print("Sum is:",sum)

num=int(input("enter a number"))
fact=1
for i in range(1,num+1):
    fact=fact*i
print("Factorial is:",fact)