# num=int(input("enter a number"))
# sum=0
# while (num!=0):
#     rem=num%10
#     sum=sum+rem
#     num=num//10
# print(sum)

# num=int(input("Enter a number"))
# sum=0
# while (num!=0):
#     rem=sum%10
#     sum=sum+rem
#     num=num//10

# num=int(input("Enter a number:"))
# temp=num
# sum=0
# while temp>0:
#     digit=temp%10
#     sum=sum+digit
#     temp=temp//10
# if num % sum ==0:
#     print("Niven numbber")
# else:
#     print("Not  a niiven number")


# num=int(input("Enter a number"))
# sum=0
# og=num
# while (num !=0):
#     rem=num%10
#     sum=sum+rem
#     num=num //10
# if (og % sum ==0):
#     print("Niven number")
# else:
#     print("not a niven a number")


num = int(input("Enter a number"))
sum=0
og=sum

while (num!=0):
    rem=num%10
    sum=sum+(rem**3)
    num = num //10
if sum == og:
    print("Arm strong number")
else:
    print("Not a arm strong number")
    