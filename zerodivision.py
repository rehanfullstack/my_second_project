try:
    n1=int(input("Enter a number"))
    n2=int(input("Enter a number"))
    div = (n1/n2)
    print(div)
except ZeroDivisionError as e:
    print(e)