# wap to print 1-10 using for llop
for i in range(1,11):
    print(i)

#using while
i = 1
while (i<=10):
    print(i)
    i = i + 1

i = 2
while(i<=100):
    print(i)
    i = i+2

for i in range(2,101,2):
    print(i)

num = int(input("Enter a number"))
for i in range(1,11):
    print(num,"*",i,"=",num*i)

num = int(input("Enter a number"))
i =1
while (i !=11):
    print(num,"*",i,"=",i*num)
    i = i+1