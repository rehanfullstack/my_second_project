n1=int(input("Enter a number"))

reverse =0
while (n1>0):
    rem=n1%10
    reverse=reverse*10+rem
    n1=n1//10
print("Reersed number is",reverse)